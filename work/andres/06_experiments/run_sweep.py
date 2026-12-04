"""Explore next-day craving models using only the published development export."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from importlib.metadata import version
import json
from pathlib import Path
import platform
import tempfile
import warnings

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.linear_model import ElasticNet, Lasso
from sklearn.model_selection import ParameterGrid
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits
from xgboost import __version__ as xgb_version

from run_development import (
    DATA, FAMILIES, HERE, SEED, digest, effective_defaults, fold_blocks, in_days,
    load_development, make_preprocessor, make_regressor, require,
)


CURRENT = HERE / "runs/development_v1"
BACKWARD_SIZES = (22, 20, 16, 12, 8, 5)
PERMUTATION_SIZES = (22, 20, 16, 12, 8, 5, 3)
PCA_SIZES = (3, 5, 8, 12, 16, 20, 24)
SELECTION_DAYS = 2
PERMUTATION_REPEATS = 8
TREE_SELECTOR_CAP = {"random_forest": 20, "xgboost": 100}
STOP_MAX_TREES = 500
LINEAR_SETTINGS = {"max_iter": 30000, "tol": 1e-5, "selection": "cyclic"}
INPUTS = ("features.csv", "targets.csv", "history_baselines.csv", "fold_memberships.csv")


@dataclass(frozen=True)
class Candidate:
    family: str
    method: str
    settings: dict
    variant: str = "reference"
    size: int | None = None
    stop_days: int = 0
    patience: int = 0


@dataclass
class Block:
    number: int
    fit: pd.MultiIndex
    forecast: pd.MultiIndex
    score: pd.MultiIndex
    matrices: dict = field(default_factory=dict)
    selection: dict = field(default_factory=dict)


def estimator(family, settings):
    if family == "lasso":
        return Lasso(**LINEAR_SETTINGS, **settings)
    if family == "elastic_net":
        return ElasticNet(**LINEAR_SETTINGS, **settings)
    return make_regressor(family, settings)


def fitted(engine, x, y):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        engine.fit(x, y)
    require(not caught, f"Fit warnings for {engine}: {[str(item.message) for item in caught]}")
    return engine


def days(keys):
    return keys.get_level_values("target_day").to_numpy()


def window(keys):
    return [int(days(keys).min()), int(days(keys).max())]


def split_tail(keys, count):
    last = int(days(keys).max())
    earlier = keys[days(keys) <= last - count]
    tail = in_days(keys, last - count + 1, last)
    require(len(earlier) and len(tail) and days(earlier).max() < days(tail).min(),
            "Internal fitting and selection days must be chronological")
    return earlier, tail


def slices(fit, score):
    return {"fit_target_days": window(fit), "fit_rows": len(fit),
            "score_target_days": window(score), "score_rows": len(score)}


def predictor_variants(groups):
    reference = groups["reference"]
    sets = {
        "profile": reference[:4],
        "craving_history": [c for c in reference if c.startswith("Overall_Craving_Score_")],
        "pouch_history": [c for c in reference if c.startswith("Pouches_Per_Day_")],
        "pouch_strength": ["Pouch_Strength_mg"],
    }
    require([c for columns in sets.values() for c in columns] == reference and len(reference) == 23,
            "Published reference or feature-group boundaries changed")
    variants = {key: groups[key] for key in ("reference", "add_psychology", "add_habits", "add_both")}
    for name, columns in sets.items():
        variants[f"drop_{name}"] = [c for c in reference if c not in columns]
    variants["history_only"] = sets["craving_history"] + sets["pouch_history"]
    variants["craving_only"] = sets["craving_history"]
    return variants, sets


def grid(family):
    grids = {
        "ridge": {"alpha": [0.03, 0.1, 0.3, 0.6, 1, 2, 3, 5, 8, 12, 20, 40, 100]},
        "random_forest": {"n_estimators": [100], "max_depth": [3, 5, 7],
                          "min_samples_leaf": [5, 20, 60, 120], "max_features": [0.6, 1.0]},
        "xgboost": {"n_estimators": [100, 200], "max_depth": [1, 2, 3],
                    "learning_rate": [0.03, 0.06, 0.1], "reg_lambda": [1, 10]},
        "lasso": {"alpha": [0.0001, 0.0003, 0.001, 0.003, 0.01, 0.03, 0.1]},
        "elastic_net": {"alpha": [0.0001, 0.0003, 0.001, 0.003, 0.01, 0.03, 0.1],
                        "l1_ratio": [0.1, 0.5, 0.9]},
    }
    return list(ParameterGrid(grids[family]))


class Sweep:
    def __init__(self, features, target, categorical, variants, workers):
        self.features = features
        self.target = target
        self.categorical = categorical
        self.variants = variants
        self.workers = workers

    def matrices(self, block, family, columns, fit, score):
        # Column-wise preprocessing makes each source feature's transformed block independent.
        style = "ridge" if family in ("ridge", "lasso", "elastic_net") else "trees"
        key = (style, tuple(columns), window(fit)[1], *window(score))
        if key not in block.matrices:
            x_fit = self.features.loc[fit, columns]
            processor, numeric, nominal, dropped = make_preprocessor(x_fit, self.categorical, style)
            train = processor.fit_transform(x_fit)
            scored = processor.transform(self.features.loc[score, columns])
            require(train.shape[1] == scored.shape[1] and np.isfinite(train).all()
                    and np.isfinite(scored).all(), "Invalid transformed matrix")
            numeric_start = processor.output_indices_["numeric"].start
            missing_start = processor.output_indices_["missing"].start
            nominal_start = processor.output_indices_["nominal"].start
            positions = {c: [] for c in columns}
            for i, name in enumerate(numeric, numeric_start):
                positions[name].append(i)
            if numeric:
                indicators = processor.named_transformers_["missing"].features_
                for i, source in enumerate(indicators, missing_start):
                    positions[numeric[source]].append(i)
            if nominal:
                categories = processor.named_transformers_["nominal"].named_steps["onehotencoder"].categories_
                for name, levels in zip(nominal, categories, strict=True):
                    positions[name].extend(range(nominal_start, nominal_start + len(levels)))
                    nominal_start += len(levels)
            require(sorted(i for group in positions.values() for i in group) == list(range(train.shape[1])),
                    "Raw predictor blocks must partition the transformed columns")
            block.matrices[key] = (train, scored, positions, dropped)
        return block.matrices[key]

    def derive_selection(self, block, family, settings, method):
        key = (family, tuple(sorted(settings.items())), method)
        if key in block.selection:
            return block.selection[key]
        reference = self.variants["reference"]
        fit, tail = split_tail(block.fit, SELECTION_DAYS)
        train, held, positions, _ = self.matrices(block, family, reference, fit, tail)
        y = self.target.loc[fit].to_numpy()
        truth = self.target.loc[tail].to_numpy()
        trace = {"selection_window": slices(fit, tail)}
        if method == "backward":
            selector = dict(settings)
            if family in TREE_SELECTOR_CAP:
                selector["n_estimators"] = min(selector["n_estimators"], TREE_SELECTOR_CAP[family])
            remaining = reference.copy()
            steps = []
            while len(remaining) > min(BACKWARD_SIZES):
                def removal_score(removed):
                    indices = sorted(i for c in remaining if c != removed for i in positions[c])
                    model = fitted(estimator(family, selector), train[:, indices], y)
                    return float(np.abs(model.predict(held[:, indices]) - truth).mean())

                errors = [removal_score(c) for c in remaining]
                removed = min(zip(errors, range(len(remaining)), remaining))[2]
                error_by_removed = dict(zip(remaining, errors))
                remaining.remove(removed)
                steps.append({"removed": removed, "retained": remaining.copy(),
                              "selection_mae": error_by_removed[removed],
                              "trial_mae_by_removed": error_by_removed})
            trace.update(selector_settings=selector, steps=steps)
            subsets = {len(step["retained"]): step["retained"] for step in steps}
        else:
            rng = np.random.default_rng(SEED)
            by_day = [np.flatnonzero(days(tail) == day) for day in np.unique(days(tail))]
            permutations = []
            for _ in range(PERMUTATION_REPEATS):
                index = np.arange(len(tail))
                for group in by_day:
                    index[group] = rng.permutation(group)
                permutations.append(index)
            model = fitted(estimator(family, settings), train, y)
            baseline = float(np.abs(model.predict(held) - truth).mean())
            increases = {}
            for source, indices in positions.items():
                values = []
                for order in permutations:
                    shuffled = held.copy()
                    shuffled[:, indices] = held[order][:, indices]
                    values.append(float(np.abs(model.predict(shuffled) - truth).mean() - baseline))
                increases[source] = values
            ranking = sorted(reference, key=lambda c: (-np.mean(increases[c]), reference.index(c)))
            trace.update(baseline_mae=baseline, ranking=ranking, repeat_mae_increases=increases)
            subsets = {n: [c for c in reference if c in ranking[:n]] for n in PERMUTATION_SIZES}
        block.selection[key] = (subsets, trace)
        return subsets, trace

    def predict(self, block, candidate, score):
        family, method, settings = candidate.family, candidate.method, candidate.settings
        columns = self.variants[candidate.variant]
        if method in ("backward", "permutation"):
            subsets, _ = self.derive_selection(block, family, settings, method)
            columns = subsets[candidate.size]
        train, held, positions, dropped = self.matrices(block, family, columns, block.fit, score)
        details = {"fit_target_days": window(block.fit), "fit_rows": len(block.fit),
                   "prediction_target_days": window(score), "retained_features": columns,
                   "dropped_all_missing": dropped, "input_columns": train.shape[1]}
        if method == "pca":
            scaler = StandardScaler()
            pca = PCA(n_components=candidate.size, svd_solver="full")
            train = pca.fit_transform(scaler.fit_transform(train))
            held = pca.transform(scaler.transform(held))
            details.update(components=candidate.size,
                           explained_variance_ratio=pca.explained_variance_ratio_.tolist(),
                           cumulative_explained_variance=float(pca.explained_variance_ratio_.sum()))
        if method == "early_stopping":
            fit, stop = split_tail(block.fit, candidate.stop_days)
            x_fit, x_stop, _, _ = self.matrices(block, family, columns, fit, stop)
            provisional = estimator(family, {**settings, "n_estimators": STOP_MAX_TREES,
                                           "eval_metric": "mae", "early_stopping_rounds": candidate.patience})
            provisional.fit(x_fit, self.target.loc[fit], eval_set=[(x_stop, self.target.loc[stop])], verbose=False)
            rounds = int(provisional.best_iteration) + 1
            curve = provisional.evals_result()["validation_0"]["mae"]
            require(1 <= rounds <= len(curve) <= STOP_MAX_TREES, "Invalid early stopping rounds")
            require(np.isclose(curve[rounds - 1], min(curve), atol=1e-12, rtol=0),
                    "XGBoost best iteration disagrees with the stopping MAE curve")
            details.update(stopping_window=slices(fit, stop), selected_rounds=rounds,
                           tested_rounds=len(curve), stopping_mae_curve=curve)
            settings = {**settings, "n_estimators": rounds}
        model = fitted(estimator(family, settings), train, self.target.loc[block.fit].to_numpy())
        if family in ("lasso", "elastic_net"):
            details["nonzero_features"] = [c for c in columns if np.any(np.abs(model.coef_[positions[c]]) > 1e-10)]
            details["nonzero_encoded_columns"] = int(np.count_nonzero(np.abs(model.coef_) > 1e-10))
            details["iterations"] = int(model.n_iter_)
        prediction = model.predict(held).astype("float64")
        require(np.isfinite(prediction).all(), f"Nonfinite predictions for {candidate}")
        return pd.Series(prediction, index=score), details

    def batch(self, blocks, candidates, *, outer=False):
        def predict_block(block):
            keys = block.forecast if outer else block.score
            return [self.predict(block, candidate, keys) for candidate in candidates]

        # Independent windows share no fitted models or cache entries.
        with ThreadPoolExecutor(max_workers=self.workers) as pool:
            return list(pool.map(predict_block, blocks))


def save_csv(frame, path, *, index=False):
    frame.to_csv(path, index=index, lineterminator="\n", float_format="%.17g")


def save_json(value, path):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8", newline="\n")


def evaluate(destination, workers):
    require(not destination.exists(), f"Choose a new run directory: {destination}")
    manifest_path = DATA / "manifest.json"
    manifest = json.loads(manifest_path.read_bytes())
    hashes = {name: digest(DATA / name) for name in INPUTS}
    for name, sha in hashes.items():
        require(sha == manifest["files"][name]["sha256"], f"Development input hash mismatch: {name}")
    features, target, history, membership, categorical = load_development(manifest)
    require(window(target.index) == window(features.index) == [2, 25]
            and window(history.index) == [2, 25] and membership.target_day.max() == 20,
            "Expected development rows only")
    folds, inner_keys = fold_blocks(features, target, membership, manifest)
    blocks = [Block(*fold) for fold in folds]
    variants, groups = predictor_variants(manifest["predictor_groups"])
    current = json.loads((CURRENT / "run.json").read_bytes())
    require(current["manifest_sha256"] == digest(manifest_path), "Reference used a different development manifest")
    selected = current["selected_per_family"]
    current_outer = pd.read_csv(CURRENT / "family_validation.csv").set_index("family")["mae"]
    current_median = pd.read_csv(CURRENT / "feature_validation.csv").set_index("method").at["historical_median", "mae"]
    sweep = Sweep(features, target, categorical, variants, workers)
    candidates, ranking, folds_report, audit = {}, {}, [], {}
    inner_forecasts = {}

    def stage(label, specs):
        ids = [f"c{i:03d}" for i in range(len(candidates) + 1, len(candidates) + len(specs) + 1)]
        candidates.update(zip(ids, specs))
        print(f"{label} — {len(specs)} configurations", flush=True)
        outputs = sweep.batch(blocks, specs)
        for cid, candidate, parts in zip(ids, specs, zip(*outputs), strict=True):
            preds = pd.concat([prediction for prediction, _ in parts])
            require(preds.index.equals(inner_keys), f"Inner scoring keys changed for {cid}")
            inner_forecasts[cid] = preds
            error = (preds - target.loc[inner_keys]).abs()
            for block, (prediction, detail) in zip(blocks, parts, strict=True):
                fold_error = (prediction - target.loc[prediction.index]).abs()
                folds_report.append({"candidate": cid, "fold": block.number, "scored_rows": len(fold_error),
                                     "absolute_error_sum": float(fold_error.sum()), "mae": float(fold_error.mean())})
                audit.setdefault(cid, {})[str(block.number)] = detail
            family_ref = selected.get(candidate.family, selected["ridge"])
            mae = float(error.mean())
            ranking[cid] = {"candidate": cid, "family": candidate.family, "method": candidate.method,
                            "variant": candidate.variant, "size": candidate.size, "scored_rows": len(error),
                            "pooled_mae": mae, "gain_vs_current": family_ref["inner_pooled_mae"] - mae}
        top = best(ids)
        print(f"{label} — best {top} pooled MAE {ranking[top]['pooled_mae']:.6f}", flush=True)
        return ids

    def best(ids):
        return min(ids, key=lambda cid: (ranking[cid]["pooled_mae"], cid))

    current_ids = dict(zip(FAMILIES, stage("Published reference replay", [
        Candidate(family, "current", selected[family]["settings"]) for family in FAMILIES])))
    for family, cid in current_ids.items():
        np.testing.assert_allclose(ranking[cid]["pooled_mae"], selected[family]["inner_pooled_mae"], atol=1e-12, rtol=0)

    anchors = {}
    method_winners = dict()
    for family in (*FAMILIES, "lasso", "elastic_net"):
        ids = stage(f"{family} reference grid",
                    [Candidate(family, "grid", settings) for settings in grid(family)])
        anchor = candidates[best(ids)].settings
        if family == "random_forest":
            refinement = [{"n_estimators": n} for n in (200, 400)]
            refinement += [{"max_depth": n} for n in (2, 4, 6)]
            refinement += [{"max_features": 0.8}]
        elif family == "xgboost":
            refinement = [{"min_child_weight": w, "reg_lambda": reg} for w in (5, 15) for reg in (1, 10)]
            refinement += [{"n_estimators": n} for n in (300, STOP_MAX_TREES)]
        else:
            refinement = []
        if refinement:
            ids += stage(f"{family} grid refinement",
                         [Candidate(family, "grid", {**anchor, **change}) for change in refinement])
        method_winners[family, "grid"] = best(ids)
        anchors[family] = candidates[best([current_ids[family], *ids]) if family in current_ids else best(ids)].settings

    for family in FAMILIES:
        settings = anchors[family]
        experiments = {
            "ablation": [Candidate(family, "ablation", settings, variant) for variant in variants
                         if variant != "reference"],
            "backward": [Candidate(family, "backward", settings, size=n) for n in BACKWARD_SIZES],
            "permutation": [Candidate(family, "permutation", settings, size=n) for n in PERMUTATION_SIZES],
            "pca": [Candidate(family, "pca", settings, size=n) for n in PCA_SIZES],
        }
        for method, specs in experiments.items():
            method_winners[family, method] = best(stage(f"{family} {method}", specs))

    settings = {k: v for k, v in anchors["xgboost"].items() if k != "n_estimators"}
    control = stage("XGBoost 500-round early stopping control",
                    [Candidate("xgboost", "stop_control", {**settings, "n_estimators": STOP_MAX_TREES})])[0]
    method_winners["xgboost", "early_stopping"] = best(stage("XGBoost early stopping", [
        Candidate("xgboost", "early_stopping", settings, stop_days=tail, patience=patience)
        for tail in (1, 2) for patience in (15, 35)
    ]))

    ordered = sorted(ranking, key=lambda cid: (ranking[cid]["pooled_mae"], cid))
    family_winners = {family: next(cid for cid in ordered if candidates[cid].family == family)
                      for family in (*FAMILIES, "lasso", "elastic_net")}
    shortlist = set(current_ids.values()) | set(method_winners.values()) | set(family_winners.values()) | {control}
    outer_ids = [cid for cid in ordered if cid in shortlist]
    train = in_days(target.index, 2, 20)
    outer_keys = in_days(features.index, 21, 25)
    truth = target.reindex(outer_keys).dropna()
    require((len(train), len(outer_keys), len(truth)) == (18789, 5000, 4932), "Outer cohort mismatch")
    outer = Block(0, train, outer_keys, truth.index)
    print(f"Days 21–25 — scoring the {len(outer_ids)} frozen candidates", flush=True)
    results = sweep.batch([outer], [candidates[cid] for cid in outer_ids], outer=True)[0]
    forecasts = {cid: pred for cid, (pred, _) in zip(outer_ids, results, strict=True)}
    forecasts["historical_median"] = history.loc[outer_keys, "historical_median"]
    scores, by_day = [], []
    for cid, prediction in forecasts.items():
        errors = (prediction.loc[truth.index] - truth).abs()
        mae = float(errors.mean())
        family = candidates[cid].family if cid in candidates else None
        reference_family = family if family in FAMILIES else "ridge"
        scores.append({"candidate": cid, "family": family or "baseline",
                       "method": candidates[cid].method if family else "historical_median",
                       "inner_family_winner": family_winners.get(family) == cid,
                       "pooled_inner_mae": ranking[cid]["pooled_mae"] if family else
                       float((history.loc[inner_keys, "historical_median"] - target.loc[inner_keys]).abs().mean()),
                       "validation_mae": mae, "gain_vs_current": float(current_outer[reference_family]) - mae,
                       "gain_vs_historical_median": float(current_median) - mae,
                       "forecast_rows": len(prediction), "scored_rows": len(errors)})
        for day, values in errors.groupby(level="target_day"):
            by_day.append({"candidate": cid, "target_day": int(day), "scored_rows": len(values),
                           "mae": float(values.mean())})
    by_id = {row["candidate"]: row["validation_mae"] for row in scores}
    for family, cid in current_ids.items():
        np.testing.assert_allclose(by_id[cid], current_outer[family], atol=1e-12, rtol=0)
    np.testing.assert_allclose(by_id["historical_median"], current_median, atol=1e-12, rtol=0)
    for cid, (_, details) in zip(outer_ids, results, strict=True):
        audit[cid]["outer"] = details

    selection_traces = {str(block.number): {
        f"{family}/{method}": trace for (family, _, method), (_, trace) in block.selection.items()
    } for block in [*blocks, outer]}
    record = {"python": platform.python_version(), "platform": platform.platform(), "workers": workers,
              "seed": SEED, "threads_per_estimator": 1, "test_evaluation_performed": False,
              "manifest_sha256": digest(manifest_path), "development_input_sha256": hashes,
              "source_runners_sha256": {name: digest(HERE / name, text=True)
                                        for name in ("run_sweep.py", "run_development.py", "requirements.txt")},
              "reference_sha256": {name: digest(CURRENT / name, text=True)
                                   for name in ("run.json", "family_validation.csv", "feature_validation.csv")},
              "dependencies": {p: version(p) for p in current["dependencies"] if p != "xgboost"},
              "xgboost_version": xgb_version,
              "folds": manifest["counts"]["folds"], "validation_target_days": [21, 25],
              "variants": variants, "reference_groups": groups, "anchors": anchors,
              "effective_reference_defaults": effective_defaults(),
              "linear_settings": LINEAR_SETTINGS, "selector_tail_days": SELECTION_DAYS,
              "backward_tree_caps": TREE_SELECTOR_CAP, "permutation_repeats": PERMUTATION_REPEATS,
              "n_candidates": len(candidates), "candidates": {cid: asdict(c) for cid, c in candidates.items()},
              "current_ids": current_ids, "winners_by_family": family_winners,
              "winners_by_method": {f"{f}/{m}": cid for (f, m), cid in method_winners.items()},
              "early_stopping_control": control, "outer_candidate_ids": outer_ids}

    with tempfile.TemporaryDirectory(prefix="sweep-", dir=destination.parent) as stage_path:
        folder = Path(stage_path) / "run"
        (folder / "tmp").mkdir(parents=True)
        save_csv(pd.DataFrame([{"rank": i, **ranking[cid]} for i, cid in enumerate(ordered, 1)]),
                 folder / "rankings.csv")
        save_csv(pd.DataFrame(folds_report), folder / "fold_scores.csv")
        save_csv(pd.DataFrame(scores), folder / "validation.csv")
        save_csv(pd.DataFrame(by_day), folder / "validation_by_day.csv")
        save_csv(pd.DataFrame(inner_forecasts, index=inner_keys), folder / "tmp/inner_predictions.csv", index=True)
        save_csv(pd.DataFrame(forecasts, index=outer_keys), folder / "tmp/validation_predictions.csv", index=True)
        save_json(audit, folder / "candidate_details.json")
        save_json(selection_traces, folder / "selection_traces.json")
        record["output_sha256"] = {path.relative_to(folder).as_posix(): digest(path) for path in sorted(folder.rglob("*"))
                                  if path.is_file()}
        save_json(record, folder / "run.json")
        folder.rename(destination)
    print(f"Saved sweep to {destination}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    options = parser.parse_args()
    require(Path(options.run_id).name == options.run_id and options.run_id not in (".", ".."), "Invalid run ID")
    with threadpool_limits(limits=1):
        evaluate(HERE / "runs" / options.run_id, options.workers)
