"""Recompute the feature-comparison metrics from saved forecasts and observed keys."""

import argparse
import json
import math
from pathlib import Path

from verify_development import BASELINES, DATA, HERE, TARGET, VARIANTS, check, close, key, load_scores, rows, score, sha


METHODS = (*VARIANTS, *BASELINES)


def verify_scores(saved, predictions, truth, forecast_count):
    by_method = {row["method"]: row for row in saved}
    check(len(saved) == len(METHODS) and by_method.keys() == set(METHODS), "Wrong metric methods")
    recalculated = {method: score(predictions, truth, method) for method in METHODS}
    reference_mae = recalculated["reference"]["mae"]
    for method, metrics in recalculated.items():
        row = by_method[method]
        check((int(row["forecast_rows"]), int(row["scored_rows"])) == (forecast_count, len(truth)),
              f"Wrong forecast or scoring count for {method}")
        metrics["delta_mae_vs_reference"] = reference_mae - metrics["mae"]
        for name, value in metrics.items():
            close(row[name], value, f"{method} {name}")
    return {"forecast_rows": forecast_count, "scored_rows": len(truth), "metrics": recalculated}


def verify(folder):
    record = json.loads((folder / "run.json").read_bytes())
    check(record["stage"] == "fixed_family_feature_comparison", "Wrong experiment stage")
    manifest_path = DATA / "manifest.json"
    check(record["manifest_sha256"] == sha(manifest_path), "Development manifest changed")
    manifest = json.loads(manifest_path.read_bytes())
    selection_path = HERE / record["selection_record"]
    check(record["selection_record_sha256"] == sha(selection_path), "Family selection record changed")
    selection = json.loads(selection_path.read_bytes())
    family = selection["development_selected_family"]
    selected = selection["selected_per_family"][family]
    check((record["family"], record["candidate"], record["settings"]) ==
          (family, selected["candidate"], selected["settings"]), "Comparison did not hold the selected model fixed")
    for path, expected in record["output_sha256"].items():
        check(sha(folder / path) == expected, f"Output hash mismatch: {path}")
    for name in ("features.csv", "targets.csv", "history_baselines.csv"):
        check(sha(DATA / name) == manifest["files"][name]["sha256"], f"Development input changed: {name}")

    check(record["fit_target_days"] == [2, 20] and record["validation_target_days"] == [21, 25],
          "Unexpected comparison periods")
    expected_forecasts = {key(row) for row in rows(DATA / "features.csv") if 21 <= int(row["target_day"]) <= 25}
    prediction_path = folder / "tmp/validation_predictions.csv"
    predictions = load_scores(prediction_path)
    check(predictions.keys() == expected_forecasts and len(predictions) == 5000, "Wrong validation forecast keys")
    check(tuple(next(iter(predictions.values())))[2:] == METHODS, "Wrong forecast methods")

    outcomes = load_scores(DATA / "targets.csv")
    fitting = [float(row[TARGET]) for (_, day), row in outcomes.items() if 2 <= day <= 20]
    truth = {k: float(row[TARGET]) for k, row in outcomes.items() if k in expected_forecasts}
    check((len(fitting), len(truth)) == (18789, 4932), "Wrong number of training or scoring outcomes")
    check(all(math.isfinite(value) for value in (*fitting, *truth.values())), "Nonfinite outcome")
    history = load_scores(DATA / "history_baselines.csv")
    training_mean = math.fsum(fitting) / len(fitting)
    for k, row in predictions.items():
        check(all(math.isfinite(float(row[method])) for method in METHODS), f"Nonfinite prediction at {k}")
        close(row["training_mean"], training_mean, f"Training mean at {k}")
        for method in BASELINES[1:]:
            close(row[method], float(history[k][method]), f"{method} at {k}")

    overall = verify_scores(rows(folder / "feature_validation.csv"), predictions, truth, len(predictions))
    saved_daily = rows(folder / "validation_by_day.csv")
    check(len(saved_daily) == 5 * len(METHODS), "Wrong number of daily metric rows")
    daily = {}
    for day in range(21, 26):
        day_truth = {k: value for k, value in truth.items() if k[1] == day}
        day_rows = [row for row in saved_daily if int(row["target_day"]) == day]
        forecast_count = sum(target_day == day for _, target_day in predictions)
        daily[day] = verify_scores(day_rows, predictions, day_truth, forecast_count)

    daily_improvements = {method: sum(day["metrics"][method]["delta_mae_vs_reference"] > 0
                                      for day in daily.values()) for method in METHODS[1:]}
    return {
        "status": "passed", "absolute_tolerance": 1e-12,
        "forecast_sha256": sha(prediction_path), "outcomes_sha256": sha(DATA / "targets.csv"),
        "fit_rows": len(fitting), "overall": overall, "by_target_day": daily,
        "days_with_lower_mae_than_reference": daily_improvements,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    folder = (HERE / "runs" / args.run_id).resolve()
    check(folder.parent == HERE / "runs", "Run must be a direct child of 06_experiments/runs")
    result = verify(folder)
    path = folder / "metrics_verification.json"
    content = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if path.exists():
        check(path.read_text(encoding="utf-8") == content, "Existing independent metrics differ")
    else:
        path.write_text(content, encoding="utf-8", newline="\n")
    overall = result["overall"]
    print(f"Verified MAE, RMSE, R², and MAE differences for {len(METHODS)} methods overall and on five days.")
    print(f"Forecast keys: {overall['forecast_rows']:,}. Scored keys: {overall['scored_rows']:,}.")
