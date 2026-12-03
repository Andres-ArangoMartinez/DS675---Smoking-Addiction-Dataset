"""Andres's individual experiment on the approved development split."""

import argparse
import hashlib
import json
import platform
import random
import subprocess
import sys
import tempfile
import warnings
from importlib.metadata import version
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import MissingIndicator, SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits
from xgboost import XGBRegressor, __version__ as xgb_version


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = ROOT / "data/processed/next_day/development"
KEY = ["Participant_ID", "target_day"]
TARGET = "Overall_Craving_Score"
FAMILIES = ("ridge", "random_forest", "xgboost")
VARIANTS = ("reference", "add_psychology", "add_habits", "add_both")
SEED = 42


def require(condition, description):
    if not condition:
        raise ValueError(description)


def digest(path, *, text=False):
    data = path.read_text(encoding="utf-8").encode() if text else path.read_bytes()
    return hashlib.sha256(data).hexdigest()


def candidate_lists():
    grids = {
        "random_forest": {"n_estimators": (100, 200), "max_depth": (5, 10, 20),
                          "min_samples_leaf": (1, 5, 10), "max_features": (0.6, 1.0)},
        "xgboost": {"n_estimators": (100, 200), "max_depth": (2, 4, 6),
                    "learning_rate": (0.03, 0.1), "reg_lambda": (1, 10)},
    }
    choices = {"ridge": [{"alpha": value} for value in (0.01, 0.1, 1, 10, 100)]}
    for family, grid in grids.items():
        order = random.Random(SEED).sample(list(product(*grid.values())), 12)
        choices[family] = [dict(zip(grid, values)) for values in order]
    return choices


def make_regressor(family, params):
    if family == "ridge":
        return Ridge(**params)
    if family == "random_forest":
        return RandomForestRegressor(random_state=SEED, n_jobs=1, **params)
    if family == "xgboost":
        return XGBRegressor(objective="reg:squarederror", tree_method="hist", device="cpu",
                            random_state=SEED, n_jobs=1, **params)
    raise ValueError(f"Unknown model family: {family}")


def read_export(stem, strings=()):
    return pd.read_csv(DATA / (stem + ".csv"), dtype=dict.fromkeys([KEY[0], *strings], object),
                       na_values=[""], keep_default_na=False, float_precision="round_trip")


def load_development(manifest):
    categorical = [f["name"] for f in manifest["files"]["features.csv"]["columns"]
                   if f["type"] == "string" and f["name"] != KEY[0]]
    features = read_export("features", categorical).set_index(KEY).sort_index()
    target = read_export("targets").set_index(KEY)[TARGET].sort_index()
    history = read_export("history_baselines").set_index(KEY).sort_index()
    membership = read_export("fold_memberships", ("role",))
    require(features.index.is_unique and target.index.is_unique and history.index.equals(features.index),
            "Duplicate or mismatched participant-day keys")
    require(features.index.get_level_values("target_day").max() == 25, "Expected development through day 25")
    require(np.array_equal(features.origin_day + 1, features.index.get_level_values("target_day")),
            "Forecast origin must precede the target by one day")
    return features, target, history, membership, categorical


def in_days(index, low, high):
    return index[(index.get_level_values("target_day") >= low) & (index.get_level_values("target_day") <= high)]


def fold_blocks(features, target, membership, manifest):
    blocks = []
    for fold in manifest["counts"]["folds"]:
        number = fold["fold"]
        rows = membership.loc[membership.fold.eq(number)]
        fit = pd.MultiIndex.from_frame(rows.loc[rows.role.eq("fit"), KEY]).sort_values()
        scored = pd.MultiIndex.from_frame(rows.loc[rows.role.eq("validation"), KEY]).sort_values()
        forecast = in_days(features.index, *fold["validation_target_days"])
        require(len(fit) == fold["fit_rows"] and fit.equals(in_days(target.index, *fold["fit_target_days"])),
                f"Fit keys disagree with fold {number}")
        require(len(scored) == fold["validation_rows"] and scored.equals(target.reindex(forecast).dropna().index),
                f"Scoring keys disagree with fold {number}")
        require(fit.get_level_values("target_day").max() < forecast.get_level_values("target_day").min(),
                f"Fold {number} has overlapping or reversed fit and validation dates")
        blocks.append((number, fit, forecast, scored))
    all_scored = blocks[0][3].append([b[3] for b in blocks[1:]])
    require(len(all_scored) == 9888 and all_scored.is_unique, "Inner validation keys must be unique across folds")
    return blocks, all_scored


def make_preprocessor(fit, categorical, family):
    dropped = fit.columns[fit.isna().all()].tolist()
    numeric = [c for c in fit if c not in categorical and c not in dropped]
    nominal = [c for c in fit if c in categorical and c not in dropped]
    numeric_steps = [SimpleImputer(strategy="median")]
    if family == "ridge":
        numeric_steps.append(StandardScaler())
    processor = ColumnTransformer([
        ("numeric", make_pipeline(*numeric_steps), numeric),
        ("missing", MissingIndicator(features="missing-only", error_on_new=False), numeric),
        ("nominal", make_pipeline(SimpleImputer(strategy="most_frequent"),
                                 OneHotEncoder(handle_unknown="ignore", sparse_output=False)), nominal),
    ], sparse_threshold=0)
    return processor, numeric, nominal, dropped


def fit_predict(features, target, categorical, fit_keys, forecast_keys, columns, family, settings):
    x_fit = features.loc[fit_keys, columns]
    y_fit = target.loc[fit_keys]
    x_forecast = features.loc[forecast_keys, columns]
    processor, numeric, nominal, dropped = make_preprocessor(x_fit, categorical, family)
    pipeline = make_pipeline(processor, make_regressor(family, settings))
    with warnings.catch_warnings(record=True) as observed_warnings:
        warnings.simplefilter("always")
        pipeline.fit(x_fit, y_fit)
        fit_ready, forecast_ready = processor.transform(x_fit), processor.transform(x_forecast)
        require(fit_ready.shape[1] == forecast_ready.shape[1]
                and np.isfinite(fit_ready).all() and np.isfinite(forecast_ready).all(),
                f"Invalid transformed inputs for {family} {settings}")
        pred_fit = pipeline.predict(x_fit)
        pred = pipeline.predict(x_forecast)
    require(np.isfinite(pred).all() and np.isfinite(pred_fit).all(), f"Nonfinite predictions for {family}")
    audit = check_preprocessing(processor, x_fit, numeric, nominal, family)
    audit["dropped_all_missing"] = dropped
    audit["warnings"] = [str(item.message) for item in observed_warnings]
    return pd.Series(pred, index=forecast_keys, dtype="float64"), float(np.abs(y_fit - pred_fit).mean()), audit


def check_preprocessing(processor, x_fit, numeric, nominal, family):
    """Recalculate fitted statistics independently from the model's fitting frame."""
    fit_num = processor.named_transformers_["numeric"]
    medians = x_fit[numeric].median()
    np.testing.assert_allclose(fit_num.named_steps["simpleimputer"].statistics_, medians, rtol=0, atol=1e-12)
    fit_nominal = processor.named_transformers_["nominal"].named_steps
    for j, col in enumerate(nominal):
        modes = x_fit[col].dropna().mode()
        require(fit_nominal["simpleimputer"].statistics_[j] == sorted(modes)[0], f"Fitting mode mismatch: {col}")
        require(list(fit_nominal["onehotencoder"].categories_[j]) == sorted(x_fit[col].dropna().unique()),
                f"Fitting category mismatch: {col}")
    missing = processor.named_transformers_["missing"].features_.tolist()
    require(missing == np.flatnonzero(x_fit[numeric].isna().any()).tolist(), "Fitting indicator mismatch")
    record = {"numeric_medians": dict(medians), "categorical_vocabularies": {
        col: list(fit_nominal["onehotencoder"].categories_[j]) for j, col in enumerate(nominal)},
        "missing_indicators": [numeric[i] for i in missing]}
    if family == "ridge":
        filled = x_fit[numeric].fillna(medians)
        scaler = fit_num.named_steps["standardscaler"]
        np.testing.assert_allclose(scaler.mean_, filled.mean(), rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(scaler.var_, filled.var(ddof=0), rtol=1e-12, atol=1e-12)
        record["ridge_fitting_mean"] = dict(zip(numeric, scaler.mean_.tolist()))
        record["ridge_fitting_population_variance"] = dict(zip(numeric, scaler.var_.tolist()))
    return record


def metrics(prediction, truth):
    residual = (truth - prediction.loc[truth.index]).to_numpy()
    sse = np.dot(residual, residual)
    centered = truth.to_numpy() - truth.mean()
    return {"mae": float(np.abs(residual).mean()), "rmse": float(np.sqrt(sse / len(truth))),
            "r2": float(1 - sse / np.dot(centered, centered))}


def run(destination):
    require(destination.is_relative_to(HERE / "runs"), "Write the individual experiment under 06_experiments/runs")
    require(not destination.exists(), f"Choose a new run directory: {destination}")
    verifier = ROOT / "work/andres/05_data_preparation/verify_preparation.py"
    subprocess.run([sys.executable, str(verifier)], cwd=ROOT, check=True)
    manifest_path = DATA / "manifest.json"
    manifest = json.loads(manifest_path.read_bytes())
    features, target, history, membership, categorical = load_development(manifest)
    folds, inner_keys = fold_blocks(features, target, membership, manifest)
    predictor_groups = manifest["predictor_groups"]
    reference = predictor_groups["reference"]
    choices = candidate_lists()
    oof = pd.DataFrame(index=inner_keys)
    fold_metrics, pooled, audits, selected = [], [], {}, {}
    with threadpool_limits(limits=1):
        for family, candidates in choices.items():
            ranking = []
            for candidate, settings in enumerate(candidates, 1):
                key = f"{family}_{candidate:02d}"
                parts = []
                for number, fit, forecast, score in folds:
                    pred, train_mae, audit = fit_predict(features, target, categorical, fit, forecast,
                                                        reference, family, settings)
                    parts.append(pred.loc[score])
                    errors = (pred.loc[score] - target.loc[score]).abs()
                    fold_metrics.append({"candidate": key, "family": family, "fold": number,
                                         "fit_rows": len(fit), "forecast_rows": len(forecast),
                                         "scored_rows": len(score), "training_mae": train_mae,
                                         "validation_mae": float(errors.mean()), "absolute_error_sum": float(errors.sum()),
                                         "warnings": " | ".join(audit["warnings"])})
                    if candidate == 1:
                        audits[f"{family}_fold_{number}"] = audit
                result = pd.concat(parts)
                require(result.index.equals(inner_keys), f"Candidate {key} did not score all approved keys")
                oof[key] = result
                mae = float((result - target.loc[inner_keys]).abs().mean())
                ranking.append((mae, candidate, key, settings))
                pooled.append({"candidate": key, "family": family, "order": candidate,
                               "scored_rows": len(result), "pooled_mae": mae})
                print(f"{key}/{len(candidates)}: inner pooled MAE {mae:.6f}", flush=True)
            mae, order, key, settings = min(ranking)
            selected[family] = {"candidate": key, "order": order, "settings": settings, "inner_pooled_mae": mae}

        train = in_days(target.index, 2, 20)
        outer_keys = in_days(features.index, 21, 25)
        outer_truth = target.reindex(outer_keys).dropna()
        require((len(train), len(outer_keys), len(outer_truth)) == (18789, 5000, 4932), "Outer cohort mismatch")
        outer = pd.DataFrame(index=outer_keys)
        family_scores = []
        for family in FAMILIES:
            pred, train_mae, audit = fit_predict(features, target, categorical, train, outer_keys,
                                                reference, family, selected[family]["settings"])
            outer[family] = pred
            audits[f"outer_{family}"] = audit
            family_scores.append({"family": family, "candidate": selected[family]["candidate"],
                                  "scored_rows": len(outer_truth), "training_mae": train_mae,
                                  **metrics(pred, outer_truth)})
        winning = min(family_scores, key=lambda score: (score["mae"], FAMILIES.index(score["family"])))
        family = winning["family"]
        outer["reference"] = outer[family]
        for variant in VARIANTS[1:]:
            pred, _, audit = fit_predict(features, target, categorical, train, outer_keys,
                                         predictor_groups[variant], family, selected[family]["settings"])
            outer[variant] = pred
            audits[variant] = audit
    outer["training_mean"] = target.loc[train].mean()
    outer["persistence"] = history.loc[outer_keys, "persistence"]
    outer["historical_median"] = history.loc[outer_keys, "historical_median"]
    require(np.isfinite(outer.to_numpy()).all(), "All validation forecasts must be finite")
    evaluations = [{"method": method, "forecast_rows": len(outer), "scored_rows": len(outer_truth),
                    **metrics(outer[method], outer_truth)} for method in (*VARIANTS, "training_mean",
                                                                          "persistence", "historical_median")]
    for row in evaluations:
        row["delta_mae_vs_reference"] = evaluations[0]["mae"] - row["mae"]
    by_day = []
    for day, truth in outer_truth.groupby(level="target_day"):
        reference_mae = metrics(outer["reference"], truth)["mae"]
        for variant in VARIANTS:
            result = metrics(outer[variant], truth)
            by_day.append({"target_day": int(day), "variant": variant, "scored_rows": len(truth),
                           **result, "delta_mae_vs_reference": reference_mae - result["mae"]})

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ds675-write-", dir=destination.parent) as stage:
        folder = Path(stage) / "run"
        folder.mkdir()
        (folder / "tmp").mkdir()
        for name, rows in {"candidate_folds": fold_metrics, "candidate_summary": pooled,
                           "family_validation": family_scores, "feature_validation": evaluations,
                           "validation_by_day": by_day}.items():
            pd.DataFrame(rows).to_csv(folder / (name + ".csv"), lineterminator="\n", index=False, float_format="%.17g")
        oof.to_csv(folder / "tmp/inner_predictions.csv", lineterminator="\n", float_format="%.17g")
        outer.to_csv(folder / "tmp/validation_predictions.csv", lineterminator="\n", float_format="%.17g")
        audit_path = folder / "preprocessing_checks.json"
        audit_path.write_text(json.dumps(audits, indent=2, allow_nan=False) + "\n", encoding="utf-8", newline="\n")
        record = {"stage": "individual_development", "python": platform.python_version(), "platform": platform.platform(),
                  "dependencies": {**{p: version(p) for p in ("numpy", "pandas", "scipy", "scikit-learn",
                                                               "joblib", "threadpoolctl", "python-dateutil", "narwhals")},
                                   "xgboost": xgb_version},
                  "manifest_sha256": digest(manifest_path), "raw_sha256": manifest["source_sha256"],
                  "protocol_sha256": manifest["protocol_sha256"], "runner_sha256_utf8_lf": digest(Path(__file__), text=True),
                  "environment_sha256_utf8_lf": digest(HERE / "requirements.txt", text=True),
                  "predictor_groups": {name: predictor_groups[name] for name in VARIANTS},
                  "seed": SEED, "candidate_lists": choices,
                  "fixed_settings": {"random_forest": {"random_state": SEED, "n_jobs": 1},
                                     "xgboost": {"objective": "reg:squarederror", "tree_method": "hist",
                                                 "device": "cpu", "random_state": SEED, "n_jobs": 1}},
                  "effective_defaults": effective_defaults(), "folds": manifest["counts"]["folds"],
                  "selected_per_family": selected, "development_selected_family": family,
                  "output_sha256": {p.relative_to(folder).as_posix(): digest(p) for p in sorted(folder.rglob("*")) if p.is_file()}}
        (folder / "run.json").write_text(json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8", newline="\n")
        folder.rename(destination)
    print(f"Development-selected family: {family}. Outputs: {destination}", flush=True)


def effective_defaults():
    defaults = {family: make_regressor(family, {}).get_params() for family in FAMILIES}
    if np.isnan(defaults["xgboost"]["missing"]):
        defaults["xgboost"]["missing"] = "NaN"
    return defaults


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True, help="A new directory name under runs/")
    args = parser.parse_args()
    require(Path(args.run_id).name == args.run_id and args.run_id not in (".", ".."), "Invalid run ID")
    run((HERE / "runs" / args.run_id).resolve())
