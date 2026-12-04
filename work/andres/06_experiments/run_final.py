"""Freeze, forecast, and score the approved Milestone 4 evaluation in separate stages."""

import argparse
import hashlib
import json
import platform
import shutil
from datetime import datetime, timezone
from importlib.metadata import version

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits
from xgboost import __version__ as xgb_version

from run_development import (
    DATA, FAMILIES, HERE, KEY, ROOT, TARGET, VARIANTS, digest, fit_predict, in_days,
    make_regressor, metrics, require,
)
from verify_development import BASELINES, close, rows


RUNS = HERE / "runs"
PREP = HERE.parent / "05_data_preparation"
METHODS = (*VARIANTS, "kaggle_ridge", *BASELINES)
PREDICTIONS = "tmp/forecasts.csv"
DEPENDENCIES = ("numpy", "pandas", "scipy", "scikit-learn", "joblib", "threadpoolctl",
                "python-dateutil", "narwhals")
CODE = (
    ROOT / "docs/methodology.md", ROOT / "docs/Rubric.md",
    HERE.parent / "04_methodology/propose_methodology.md",
    ROOT / "data/provenance_AI_assisted/sources.json",
    PREP / "prepare.py", PREP / "verify_preparation.py",
    HERE / "run_development.py", HERE / "verify_development.py",
    HERE / "requirements.txt", HERE / "run_final.py", HERE / "verify_final.py",
)


def load_json(path):
    return json.loads(path.read_bytes())


def write_json(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def environment():
    return {"python": platform.python_version(), "platform": platform.platform(),
            "dependencies": {**{name: version(name) for name in DEPENDENCIES}, "xgboost": xgb_version}}


def freeze(folder, revision):
    """Use only the verified development records and pinned schemas to select settings."""
    manifest = load_json(DATA / "manifest.json")
    provenance = load_json(ROOT / "data/provenance_AI_assisted/sources.json")["csv"]
    require(manifest["stage"] == "development" and manifest["target_days"] == [2, 25]
            and manifest["source_sha256"] == provenance["sha256"], "Wrong development source")
    evidence = {}
    for run_id, tables, checks in (
        ("development_v1", ("family_validation.csv", "candidate_folds.csv", "candidate_summary.csv"),
         ("verification.json",)),
        ("inner_tuning_20261203", ("candidate_plan.json", "candidate_rankings.csv", "candidate_folds.csv"),
         ("verification.json",)),
        ("feature_comparison_20261203", ("feature_validation.csv", "validation_by_day.csv"),
         ("verification.json", "metrics_verification.json")),
    ):
        run_dir = RUNS / run_id
        run = load_json(run_dir / "run.json")
        for table in tables:
            require(digest(run_dir / table, text=True) == run["output_sha256"][table],
                    f"Changed development table: {run_id}/{table}")
        for check in checks:
            require(load_json(run_dir / check)["status"] == "passed", f"Unverified: {run_id}/{check}")
        evidence.update({(run_dir / name).relative_to(ROOT).as_posix(): digest(run_dir / name, text=True)
                         for name in ("run.json", *tables, *checks)})

    development = RUNS / "development_v1"
    selection = load_json(development / "run.json")
    comparison = load_json(RUNS / "feature_comparison_20261203/run.json")
    tuning = load_json(RUNS / "inner_tuning_20261203/verification.json")
    manifest_sha = digest(DATA / "manifest.json")
    require(selection["manifest_sha256"] == comparison["manifest_sha256"] == manifest_sha
            and comparison["selection_record_sha256"] == digest(development / "run.json", text=True)
            and selection["runner_sha256_utf8_lf"] == digest(HERE / "run_development.py", text=True),
            "Development records did not use the same manifest and approved runner")
    family_rows = rows(development / "family_validation.csv")
    require([row["family"] for row in family_rows] == list(FAMILIES)
            and all(int(row["scored_rows"]) == 4932 for row in family_rows), "Wrong family comparison")
    winner = min(family_rows, key=lambda row: (float(row["mae"]), FAMILIES.index(row["family"])))
    family = winner["family"]
    candidate = selection["selected_per_family"][family]
    require(family == selection["development_selected_family"] == comparison["family"]
            and winner["candidate"] == candidate["candidate"] == comparison["candidate"]
            and candidate["settings"] == comparison["settings"], "Inconsistent development selection")
    require(tuning["scored_rows_per_candidate"] == 9888, "Incorrect pooled development cohort")
    for top in tuning["top_per_family"]:
        selected = selection["selected_per_family"][top["family"]]
        require(top["candidate"] == selected["candidate"],
                "Inconsistent inner tuning result")
        close(top["pooled_mae"], selected["inner_pooled_mae"], "Pooled development MAE")

    groups = manifest["predictor_groups"]
    require({name: groups[name] for name in VARIANTS} == comparison["predictor_groups"]
            and [len(groups[name]) for name in METHODS[:5]] == [23, 28, 29, 34, 49],
            "Frozen predictor lists differ from the verified comparison and benchmark")
    env = environment()
    require(env["python"] == selection["python"] and env["dependencies"] == selection["dependencies"],
            "Use the pinned development environment")
    fitted = {name: {"family": family, "settings": candidate["settings"]} for name in VARIANTS}
    fitted["kaggle_ridge"] = {"family": "ridge", "settings": {"alpha": 1}}
    for name, fit in fitted.items():
        fit["effective_parameters"] = make_regressor(fit["family"], fit["settings"]).get_params()
        fit["predictors"] = groups[name]
        file = "kaggle_features.csv" if name == "kaggle_ridge" else "features.csv"
        text_columns = {col["name"] for col in manifest["files"][file]["columns"] if col["type"] == "string"}
        fit["categorical_predictors"] = [col for col in groups[name] if col in text_columns]

    record = {
        "stage": "frozen_before_test_preparation",
        "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
        "base_git_revision": revision,
        "code_and_protocol_sha256_utf8_lf": {p.relative_to(ROOT).as_posix(): digest(p, text=True) for p in CODE},
        "environment": env,
        "development_evidence_sha256_utf8_lf": evidence,
        "development_manifest_sha256": manifest_sha,
        "source_csv": manifest["source_csv"], "source_sha256": manifest["source_sha256"],
        "development_counts": manifest["counts"]["periods"],
        "development_selection": {"family": family, **candidate, "family_validation": family_rows},
        "fit_target_days": [2, 25], "fit_observed_rows": 23721,
        "test_target_days": [26, 30], "test_forecast_rows": 5000, "test_observed_rows": 4930,
        "key": KEY, "horizon_days": 1, "methods": METHODS, "fitted_models": fitted,
        "kaggle_notebook": "https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888",
        "preprocessing": {
            "fit": "Independently per model, using observed eligible fitting keys only. Drop all-missing predictors.",
            "numeric": "Fit median and fit-only missing indicators. For Ridge, center and scale imputed values by fit mean and population standard deviation (unit scale for constants).",
            "categorical": "Fit mode with lexicographic tie-break, then dense one-hot with all zeros for unknown levels.",
            "transform": "Use frozen fitted transforms, ordered predictors, unscaled indicators, and dense finite matrices.",
        },
        "baselines": {
            "training_mean": "Mean observed outcome over the common fitting keys.",
            "persistence": "Participant's latest observed craving through the origin day.",
            "historical_median": "Participant's median observed craving through the origin day.",
        },
        "scoring": {
            "cohort": "Common keyed observed outcomes only, preserving zeros. Equal weight per participant-day.",
            "metrics": ["mae", "rmse", "r2"],
            "r2": "1 - SSE/SST using the observed cohort mean in each reported period.",
            "prediction_precision": "Float64, no clipping or rounding before scoring, round-trip CSV.",
            "delta": "MAE(reference) - MAE(variant), pooled and by day.",
            "comparisons": list(VARIANTS[1:]),
            "bootstrap": {
                "draws": 2000, "seed": 42, "generator": "numpy Generator PCG64",
                "participant_order": "Sorted textual IDs on the scoring set.",
                "sampling": "Draw the scoring-set participant count with replacement; retain every scored row for sampled IDs including repeats. Use one set of draws for all contrasts and weight rows equally.",
                "percentiles": [2.5, 97.5], "quantile_method": "linear",
                "scope": "Pointwise interval conditional on the fitted models and these test days.",
            },
        },
    }
    folder.mkdir()
    write_json(folder / "frozen_config.json", record)
    print(f"Frozen {family} {candidate['settings']} before test preparation: {folder}")


def load_frozen(folder):
    path = folder / "frozen_config.json"
    config = load_json(path)
    for name, expected in config["code_and_protocol_sha256_utf8_lf"].items():
        require(digest(ROOT / name, text=True) == expected, f"Frozen source changed: {name}")
    require(environment() == config["environment"], "Runtime differs from frozen environment")
    require(digest(DATA / "manifest.json") == config["development_manifest_sha256"],
            "Development manifest changed")
    return config, digest(path)


def export_frame(directory, manifest, name):
    path = directory / name
    info = manifest["files"][name]
    require(digest(path) == info["sha256"], f"Export file changed: {path}")
    types = {c["name"]: object if c["type"] == "string" else "int64"
             for c in info["columns"] if c["type"] == "string" or c["name"] in ("origin_day", KEY[1])}
    frame = pd.read_csv(path, dtype=types, na_values=[""], keep_default_na=False, float_precision="round_trip")
    require(list(frame) == [c["name"] for c in info["columns"]] and len(frame) == info["rows"]
            and not frame[KEY].isna().any().any(), f"Export schema or size mismatch: {path}")
    frame = frame.set_index(KEY, verify_integrity=True).sort_index()
    if "origin_day" in frame:
        require(np.array_equal(frame.origin_day + 1, frame.index.get_level_values(KEY[1])),
                f"Invalid origin cutoff: {path}")
    return frame


def key_hash(index):
    packed = json.dumps(sorted(index.tolist()), ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(packed).hexdigest()


def write_csv(frame, path, *, index=False):
    with path.open("x", encoding="utf-8", newline="") as stream:
        frame.to_csv(stream, index=index, float_format="%.17g", lineterminator="\n")


def forecast(folder):
    config, frozen_sha = load_frozen(folder)
    require(not (folder / PREDICTIONS).exists(), "Forecasts have already been saved")
    development = load_json(DATA / "manifest.json")
    test_dir = folder / "tmp/data/test"
    test_path = test_dir / "manifest.json"
    test = load_json(test_path)
    require(test["stage"] == "test" and test["target_days"] == config["test_target_days"]
            and test["source_sha256"] == development["source_sha256"] == config["source_sha256"]
            and test["predictor_groups"] == development["predictor_groups"]
            and test["preparation_sha256"] == development["preparation_sha256"]
            and test["protocol_sha256"] == development["protocol_sha256"],
            "Test and development exports must use the same source and protocol")

    fit_target = export_frame(DATA, development, "targets.csv")[TARGET]
    fit_keys = in_days(fit_target.index, *config["fit_target_days"])
    require(fit_keys.equals(fit_target.index) and len(fit_keys) == config["fit_observed_rows"]
            and np.isfinite(fit_target).all(), "Wrong fitting outcomes")
    train = {name: export_frame(DATA, development, name) for name in ("features.csv", "kaggle_features.csv")}
    test_features = {name: export_frame(test_dir, test, name) for name in train}
    history = export_frame(test_dir, test, "history_baselines.csv")
    forecast_keys = history.index
    require(len(forecast_keys) == config["test_forecast_rows"]
            and forecast_keys.equals(in_days(forecast_keys, *config["test_target_days"]))
            and dict(history.groupby(level=KEY[1]).size()) == dict.fromkeys(range(26, 31), 1000)
            and fit_keys.intersection(forecast_keys).empty, "Wrong held-out forecast cohort")
    combined = {}
    for name, training in train.items():
        upcoming = test_features[name]
        require(forecast_keys.equals(upcoming.index) and fit_keys.isin(training.index).all()
                and training.columns.equals(upcoming.columns), f"Mismatched keys or columns: {name}")
        combined[name] = pd.concat([training, upcoming], verify_integrity=True)

    predictions = history[["origin_day"]].copy()
    audit = {}
    fit_key_sha = key_hash(fit_keys)
    with threadpool_limits(limits=1):
        for method, spec in config["fitted_models"].items():
            table = "kaggle_features.csv" if method == "kaggle_ridge" else "features.csv"
            require(spec["effective_parameters"] == make_regressor(spec["family"], spec["settings"]).get_params(),
                    f"Estimator parameters changed for {method}")
            forecast_values, fit_mae, checks = fit_predict(
                combined[table], fit_target, spec["categorical_predictors"], fit_keys, forecast_keys,
                spec["predictors"], spec["family"], spec["settings"],
            )
            require(not checks["warnings"] and forecast_values.index.equals(forecast_keys),
                    f"Fit warning or mismatched prediction keys: {method}")
            predictions[method] = forecast_values
            audit[method] = {"fit_rows": len(fit_keys), "fit_key_sha256": fit_key_sha,
                             "training_mae": fit_mae, "preprocessing": checks}

    predictions["training_mean"] = float(fit_target.mean())
    predictions[["persistence", "historical_median"]] = history[["persistence", "historical_median"]]
    require(list(predictions.columns) == ["origin_day", *config["methods"]]
            and np.isfinite(predictions.to_numpy()).all(), "Expected finite forecasts from all eight methods")
    output = folder / PREDICTIONS
    write_csv(predictions, output, index=True)
    shutil.copyfile(test_path, folder / "test_manifest.json")
    write_json(folder / "forecast_record.json", {
        "saved_at_utc": datetime.now(timezone.utc).isoformat(), "configuration_sha256": frozen_sha,
        "test_manifest_sha256": digest(test_path), "forecast_sha256": digest(output),
        "forecast_key_sha256": key_hash(forecast_keys), "forecast_rows_per_method": len(forecast_keys),
        "fitting_key_sha256": fit_key_sha, "fitting_rows": len(fit_keys),
        "training_mean": float(fit_target.mean()), "fit_audits": audit,
        "test_outcome_file_read_by_forecast_command": False,
    })
    print(f"Saved {len(predictions):,} keyed forecasts per method before scoring: {output}")


def bootstrap(predictions, truth, rules):
    """Aggregate paired absolute-error differences within each resampled participant."""
    participants, codes = np.unique(truth.index.get_level_values(KEY[0]), return_inverse=True)
    counts = np.bincount(codes)
    differences = predictions.loc[truth.index, rules["comparisons"]].sub(truth, axis="index").abs()
    differences = differences.rsub(predictions.loc[truth.index, "reference"].sub(truth).abs(), axis="index")
    sum_by_person = np.zeros((len(participants), differences.shape[1]))
    np.add.at(sum_by_person, codes, differences.to_numpy())
    spec = rules["bootstrap"]
    rng = np.random.Generator(np.random.PCG64(spec["seed"]))
    draws = rng.integers(len(participants), size=(spec["draws"], len(participants)))
    sample_means = sum_by_person[draws].sum(axis=1) / counts[draws].sum(axis=1, keepdims=True)
    return np.percentile(sample_means, spec["percentiles"], axis=0, method=spec["quantile_method"]), len(participants)


def score(folder):
    config, frozen_sha = load_frozen(folder)
    issued = load_json(folder / "forecast_record.json")
    test_path = folder / "test_manifest.json"
    require(not (folder / "score_record.json").exists()
            and issued["configuration_sha256"] == frozen_sha
            and digest(folder / PREDICTIONS) == issued["forecast_sha256"]
            and digest(test_path) == issued["test_manifest_sha256"],
            "Missing saved forecast evidence, changed input, or already scored")
    test = load_json(test_path)
    predictions = pd.read_csv(folder / PREDICTIONS, dtype={KEY[0]: object, KEY[1]: "int64"},
                              keep_default_na=False, float_precision="round_trip").set_index(KEY, verify_integrity=True)
    require(list(predictions.columns) == ["origin_day", *config["methods"]]
            and np.isfinite(predictions.to_numpy()).all()
            and key_hash(predictions.index) == issued["forecast_key_sha256"], "Invalid saved forecasts")

    truth = export_frame(folder / "tmp/data/test", test, "targets.csv")[TARGET]
    require(len(truth) == config["test_observed_rows"] and truth.index.isin(predictions.index).all()
            and np.isfinite(truth).all() and truth.between(0, 10).all(), "Invalid scoring outcomes")
    rules = config["scoring"]
    bounds, n_people = bootstrap(predictions, truth, rules)
    overall, daily, deltas = [], [], []
    for day in (None, *range(26, 31)):
        keys = truth.index if day is None else in_days(truth.index, day, day)
        forecast_count = len(predictions) if day is None else len(in_days(predictions.index, day, day))
        results = {method: metrics(predictions[method], truth.loc[keys]) for method in config["methods"]}
        for method, values in results.items():
            row = {"method": method, "forecast_rows": forecast_count, "scored_rows": len(keys), **values}
            if day is None:
                overall.append(row)
            else:
                daily.append({"target_day": day, **row})
        for i, variant in enumerate(rules["comparisons"]):
            row = {"period": "overall" if day is None else str(day), "variant": variant, "scored_rows": len(keys),
                   "delta_mae": results["reference"]["mae"] - results[variant]["mae"]}
            if day is None:
                row.update({"ci95_lower": bounds[0, i], "ci95_upper": bounds[1, i]})
            deltas.append(row)

    files = {"test_metrics.csv": overall, "test_metrics_by_day.csv": daily, "paired_mae_differences.csv": deltas}
    for name, table in files.items():
        write_csv(pd.DataFrame(table), folder / name)
    write_json(folder / "score_record.json", {
        "scored_at_utc": datetime.now(timezone.utc).isoformat(), "configuration_sha256": frozen_sha,
        "forecast_record_sha256": digest(folder / "forecast_record.json"),
        "forecast_sha256": issued["forecast_sha256"], "test_manifest_sha256": issued["test_manifest_sha256"],
        "outcomes_sha256": test["files"]["targets.csv"]["sha256"], "scored_key_sha256": key_hash(truth.index),
        "forecast_rows_per_method": len(predictions), "common_scored_rows": len(truth), "scored_participants": n_people,
        "bootstrap": rules["bootstrap"],
        "output_sha256": {name: digest(folder / name) for name in files},
    })
    print(f"Scored {len(config['methods'])} methods on {len(truth):,} shared observations from {n_people:,} participants.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("freeze", "forecast", "score"))
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--revision", help="Base Git revision for the freeze step")
    args = parser.parse_args()
    folder = (RUNS / args.run_id).resolve()
    require(folder.parent == RUNS, "Run must be a direct child of 06_experiments/runs")
    if args.stage == "freeze":
        require(args.revision and len(args.revision) == 40, "Provide the full Git base revision")
        freeze(folder, args.revision)
    elif args.stage == "forecast":
        forecast(folder)
    else:
        score(folder)


if __name__ == "__main__":
    main()
