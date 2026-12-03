"""Run and rank the approved reference candidates on the three inner folds."""

import argparse
import json
import platform
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import pandas as pd
from threadpoolctl import threadpool_limits

from run_development import (
    DATA, HERE, ROOT, SEED, candidate_lists, digest, effective_defaults,
    fit_predict, fold_blocks, load_development, require, xgb_version,
)


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8", newline="\n")


def run(destination):
    require(destination.is_relative_to(HERE / "runs"), "Run directory must be inside 06_experiments/runs")
    require(not destination.exists(), f"Choose a new run directory: {destination}")
    verifier = HERE.parent / "05_data_preparation/verify_preparation.py"
    subprocess.run([sys.executable, str(verifier)], cwd=ROOT, check=True)
    manifest_path = DATA / "manifest.json"
    manifest = json.loads(manifest_path.read_bytes())
    features, target, _, membership, categorical = load_development(manifest)
    folds, scored_keys = fold_blocks(features, target, membership, manifest)
    reference = manifest["predictor_groups"]["reference"]

    candidates = {
        family: [{"id": f"{family}_{order:02d}", "order": order, "settings": settings}
                 for order, settings in enumerate(choices, 1)]
        for family, choices in candidate_lists().items()
    }
    plan = {
        "seed": SEED,
        "predictor_group": "reference",
        "predictors": reference,
        "manifest_sha256": digest(manifest_path),
        "folds": manifest["counts"]["folds"],
        "candidates": candidates,
        "estimator_defaults_with_fixed_settings": effective_defaults(),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "dependencies": {**{name: version(name) for name in (
            "numpy", "pandas", "scipy", "scikit-learn", "joblib", "threadpoolctl",
            "python-dateutil", "narwhals",
        )}, "xgboost": xgb_version},
    }
    destination.mkdir(parents=True, exist_ok=False)
    write_json(destination / "candidate_plan.json", plan)
    print(f"Saved all candidate settings before fitting: {destination / 'candidate_plan.json'}", flush=True)

    fold_metrics, rankings = [], []
    scored_predictions = {}
    scored_target = target.loc[scored_keys]
    with threadpool_limits(limits=1):
        for family, choices in candidates.items():
            family_results = []
            for candidate in choices:
                name = candidate["id"]
                held_out = []
                for number, fit, forecast, score in folds:
                    predictions, training_mae, audit = fit_predict(
                        features, target, categorical, fit, forecast, reference, family, candidate["settings"],
                    )
                    held_out.append(predictions.loc[score])
                    errors = (held_out[-1] - target.loc[score]).abs()
                    fold_metrics.append({
                        "candidate": name, "family": family, "fold": number,
                        "fit_rows": len(fit), "forecast_rows": len(forecast), "scored_rows": len(score),
                        "training_mae": training_mae, "validation_mae": float(errors.mean()),
                        "absolute_error_sum": float(errors.sum()), "warnings": " | ".join(audit["warnings"]),
                    })
                pooled = pd.concat(held_out)
                require(pooled.index.equals(scored_keys), f"Candidate {name} did not score all approved keys")
                scored_predictions[name] = pooled
                mae = float((pooled - scored_target).abs().mean())
                family_results.append({"candidate": name, "family": family, "order": candidate["order"],
                                       "scored_rows": len(pooled), "pooled_mae": mae})
                print(f"{name}: pooled MAE {mae:.9f}", flush=True)

            family_results.sort(key=lambda row: (row["pooled_mae"], row["order"]))
            rankings.extend({"rank": rank, **row} for rank, row in enumerate(family_results, 1))

    for filename, rows in (("candidate_folds.csv", fold_metrics), ("candidate_rankings.csv", rankings)):
        pd.DataFrame(rows).to_csv(destination / filename, index=False, float_format="%.17g", lineterminator="\n")
    prediction_dir = destination / "tmp"
    prediction_dir.mkdir()
    pd.DataFrame(scored_predictions).to_csv(prediction_dir / "inner_predictions.csv",
                                           float_format="%.17g", lineterminator="\n")
    write_json(destination / "run.json", {
        "stage": "inner_tuning",
        "candidate_count": len(rankings),
        "candidate_fold_fits": len(fold_metrics),
        "scored_rows_per_candidate": len(scored_keys),
        "top_per_family": [row for row in rankings if row["rank"] == 1],
        "runner_sha256_utf8_lf": digest(Path(__file__), text=True),
        "shared_experiment_sha256_utf8_lf": digest(HERE / "run_development.py", text=True),
        "requirements_sha256_utf8_lf": digest(HERE / "requirements.txt", text=True),
        "output_sha256": {path.relative_to(destination).as_posix(): digest(path)
                          for path in sorted(destination.rglob("*")) if path.is_file()},
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True, help="A new directory name under runs/")
    args = parser.parse_args()
    require(Path(args.run_id).name == args.run_id and args.run_id not in (".", ".."), "Invalid run ID")
    run((HERE / "runs" / args.run_id).resolve())
