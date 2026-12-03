"""Compare the four predictor sets using a previously selected model."""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

from run_development import (
    DATA, HERE, ROOT, VARIANTS, digest, fit_predict, in_days, load_development, metrics, require,
)


def compare(predictions, truth):
    reference_mae = metrics(predictions["reference"], truth)["mae"]
    rows = []
    for method in predictions:
        scores = metrics(predictions[method], truth)
        rows.append({"method": method, "forecast_rows": len(predictions), "scored_rows": len(truth),
                     **scores, "delta_mae_vs_reference": reference_mae - scores["mae"]})
    return rows


def run(destination, selection_path):
    require(not destination.exists(), f"Choose a new run directory: {destination}")
    verifier = HERE.parent / "05_data_preparation/verify_preparation.py"
    subprocess.run([sys.executable, str(verifier)], cwd=ROOT, check=True)
    manifest_path = DATA / "manifest.json"
    manifest = json.loads(manifest_path.read_bytes())
    selection = json.loads(selection_path.read_bytes())
    require(selection["stage"] == "individual_development"
            and selection["manifest_sha256"] == digest(manifest_path),
            "Family selection must use the same development manifest")
    family = selection["development_selected_family"]
    candidate = selection["selected_per_family"][family]

    features, target, history, _, categorical = load_development(manifest)
    fitting_keys = in_days(target.index, 2, 20)
    forecast_keys = in_days(features.index, 21, 25)
    truth = target.reindex(forecast_keys).dropna()
    require((len(fitting_keys), len(forecast_keys), len(truth)) == (18789, 5000, 4932),
            "Unexpected fitting or validation cohort")

    predictions = pd.DataFrame(index=forecast_keys)
    groups = {variant: manifest["predictor_groups"][variant] for variant in VARIANTS}
    fitting_checks = {}
    with threadpool_limits(limits=1):
        for variant, columns in groups.items():
            forecasts, training_mae, audit = fit_predict(
                features, target, categorical, fitting_keys, forecast_keys, columns, family, candidate["settings"],
            )
            predictions[variant] = forecasts
            fitting_checks[variant] = {"training_mae": training_mae, "warnings": audit["warnings"]}

    predictions["training_mean"] = target.loc[fitting_keys].mean()
    predictions[["persistence", "historical_median"]] = history.loc[
        forecast_keys, ["persistence", "historical_median"]
    ]
    require(np.isfinite(predictions.to_numpy()).all(), "All methods must forecast every validation key")
    overall = compare(predictions, truth)
    daily = []
    for day, daily_truth in truth.groupby(level="target_day"):
        day_forecasts = predictions.loc[in_days(forecast_keys, day, day)]
        daily.extend({"target_day": int(day), **row} for row in compare(day_forecasts, daily_truth))

    with tempfile.TemporaryDirectory(prefix="feature-comparison-", dir=destination.parent) as temporary:
        stage = Path(temporary) / "run"
        stage.mkdir()
        for filename, rows in (("feature_validation.csv", overall), ("validation_by_day.csv", daily)):
            pd.DataFrame(rows).to_csv(stage / filename, index=False, float_format="%.17g", lineterminator="\n")
        (stage / "tmp").mkdir()
        predictions.to_csv(stage / "tmp/validation_predictions.csv", float_format="%.17g", lineterminator="\n")
        record = {
            "stage": "fixed_family_feature_comparison",
            "selection_record": selection_path.relative_to(HERE).as_posix(),
            "selection_record_sha256": digest(selection_path),
            "manifest_sha256": digest(manifest_path),
            "runner_sha256_utf8_lf": digest(Path(__file__), text=True),
            "shared_experiment_sha256_utf8_lf": digest(HERE / "run_development.py", text=True),
            "family": family, "candidate": candidate["candidate"], "settings": candidate["settings"],
            "predictor_groups": groups, "fit_target_days": [2, 20], "validation_target_days": [21, 25],
            "fit_rows": len(fitting_keys), "forecast_rows": len(forecast_keys), "scored_rows": len(truth),
            "training_mean": predictions["training_mean"].iloc[0], "fitting_checks": fitting_checks,
            "output_sha256": {path.relative_to(stage).as_posix(): digest(path)
                              for path in sorted(stage.rglob("*")) if path.is_file()},
        }
        (stage / "run.json").write_text(json.dumps(record, indent=2, allow_nan=False) + "\n",
                                       encoding="utf-8", newline="\n")
        require(not destination.exists(), f"Choose a new run directory: {destination}")
        stage.rename(destination)

    print(f"{family} {candidate['settings']}: {len(fitting_keys):,} fitting rows and {len(truth):,} scoring keys")
    for row in overall:
        print(f"{row['method']}: MAE {row['mae']:.9f}; change {row['delta_mae_vs_reference']:+.9f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True, help="A new directory name under runs/")
    parser.add_argument("--selection-run-id", default="development_v1", help="The completed family selection run")
    args = parser.parse_args()
    for run_id in (args.run_id, args.selection_run_id):
        require(Path(run_id).name == run_id and run_id not in (".", ".."), "Invalid run ID")
    root = HERE / "runs"
    destination = (root / args.run_id).resolve()
    selection_path = (root / args.selection_run_id / "run.json").resolve()
    require(destination.parent == root and selection_path.parent.parent == root,
            "Both run directories must be under 06_experiments/runs")
    run(destination, selection_path)
