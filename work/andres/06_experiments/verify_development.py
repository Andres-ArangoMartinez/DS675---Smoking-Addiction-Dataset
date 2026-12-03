"""Recalculate development metrics from CSV forecasts using the standard library."""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data/processed/next_day/development"
TARGET = "Overall_Craving_Score"
FAMILIES = ("ridge", "random_forest", "xgboost")
VARIANTS = ("reference", "add_psychology", "add_habits", "add_both")
BASELINES = ("training_mean", "persistence", "historical_median")


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def key(row):
    return row["Participant_ID"], int(row["target_day"])


def check(condition, description):
    if not condition:
        raise ValueError(description)


def close(actual, expected, description):
    check(math.isclose(float(actual), float(expected), rel_tol=0, abs_tol=1e-12),
          f"{description}: {actual} differs from {expected}")


def sha(path, *, text=False):
    content = path.read_text(encoding="utf-8").encode() if text else path.read_bytes()
    return hashlib.sha256(content).hexdigest()


def load_scores(path):
    source = rows(path)
    keyed = {key(row): row for row in source}
    check(len(source) == len(keyed), f"Duplicate keys in {path.name}")
    return keyed


def score(predictions, truth, method):
    errors = [value - float(predictions[k][method]) for k, value in truth.items()]
    squared = math.fsum(error * error for error in errors)
    truth_mean = mean(truth.values())
    variation = math.fsum((value - truth_mean) ** 2 for value in truth.values())
    return {"mae": math.fsum(abs(error) for error in errors) / len(errors),
            "rmse": math.sqrt(squared / len(errors)), "r2": 1 - squared / variation}


def verify(folder):
    run = json.loads((folder / "run.json").read_bytes())
    check(run["stage"] == "individual_development", "Wrong experiment stage")
    manifest_path = DATA / "manifest.json"
    check(run["manifest_sha256"] == sha(manifest_path), "Development manifest changed")
    manifest = json.loads(manifest_path.read_bytes())
    for name, info in manifest["files"].items():
        check(sha(DATA / name) == info["sha256"], f"Development input changed: {name}")
    check(run["runner_sha256_utf8_lf"] == sha(HERE / "run_development.py", text=True), "Runner changed")
    check(run["environment_sha256_utf8_lf"] == sha(HERE / "requirements.txt", text=True), "Requirements changed")
    for name, expected in run["output_sha256"].items():
        check(sha(folder / name, text=True) == expected, f"Output hash mismatch: {name}")

    truth = {key(row): float(row[TARGET]) for row in rows(DATA / "targets.csv")}
    membership = rows(DATA / "fold_memberships.csv")
    scores = {n: {key(r): truth[key(r)] for r in membership if r["fold"] == str(n) and r["role"] == "validation"}
              for n in (1, 2, 3)}
    fits = {n: sum(r["fold"] == str(n) and r["role"] == "fit" for r in membership) for n in scores}
    inner_truth = {k: value for fold in scores.values() for k, value in fold.items()}
    inner = load_scores(folder / "tmp/inner_predictions.csv")
    check(inner.keys() == inner_truth.keys() and len(inner) == 9888, "Wrong inner score keys")
    summary = rows(folder / "candidate_summary.csv")
    details = rows(folder / "candidate_folds.csv")
    detail = {(r["candidate"], int(r["fold"])): r for r in details}
    check(len(summary) == 29 and len({r["candidate"] for r in summary}) == 29 and len(detail) == len(details) == 87,
          "Expected 29 candidates and 87 distinct candidate-fold rows")
    for row in summary:
        name = row["candidate"]
        check(int(row["scored_rows"]) == len(inner_truth), f"Wrong pooled count for {name}")
        error_sum = 0.0
        for n, fold in scores.items():
            saved = detail[name, n]
            check(int(saved["fit_rows"]) == fits[n] and int(saved["scored_rows"]) == len(fold), f"Wrong counts for {name}")
            check(math.isfinite(float(saved["training_mae"])), f"Nonfinite fitting MAE for {name}")
            predictions = [float(inner[k][name]) for k in fold]
            check(all(map(math.isfinite, predictions)), f"Nonfinite inner prediction for {name}")
            total = math.fsum(abs(outcome - pred) for outcome, pred in zip(fold.values(), predictions))
            close(saved["validation_mae"], total / len(fold), f"{name}, fold {n} MAE")
            close(saved["absolute_error_sum"], total, f"{name}, fold {n} absolute-error sum")
            error_sum += total
        close(row["pooled_mae"], error_sum / len(inner_truth), f"{name} pooled MAE")
    for family, count in zip(FAMILIES, (5, 12, 12)):
        entries = [r for r in summary if r["family"] == family]
        check(len(entries) == count, f"Wrong search budget for {family}")
        best = min(entries, key=lambda r: (float(r["pooled_mae"]), int(r["order"])))
        check(best["candidate"] == run["selected_per_family"][family]["candidate"], f"Wrong candidate for {family}")

    prediction = load_scores(folder / "tmp/validation_predictions.csv")
    outer_truth = {k: outcome for k, outcome in truth.items() if 21 <= k[1] <= 25}
    forecast_keys = {key(row) for row in rows(DATA / "features.csv") if 21 <= int(row["target_day"]) <= 25}
    check(prediction.keys() == forecast_keys and len(outer_truth) == 4932 and len(prediction) == 5000,
          "Wrong family-validation keys")
    history = {key(row): row for row in rows(DATA / "history_baselines.csv") if key(row) in forecast_keys}
    training_mean = mean(y for k, y in truth.items() if 2 <= k[1] <= 20)
    for k, row in prediction.items():
        check(all(math.isfinite(float(row[m])) for m in (*FAMILIES, *VARIANTS, *BASELINES)), "Nonfinite forecast")
        close(row["training_mean"], training_mean, f"Training-mean prediction at {k}")
        for method in BASELINES[1:]:
            close(row[method], history[k][method], f"{method} at {k}")

    family_rows = rows(folder / "family_validation.csv")
    check(tuple(r["family"] for r in family_rows) == FAMILIES, "Unexpected family rows")
    for row in family_rows:
        family = row["family"]
        check(run["selected_per_family"][family]["candidate"] == row["candidate"], "Wrong outer candidate")
        for name, value in score(prediction, outer_truth, family).items():
            close(row[name], value, f"{family} outer {name}")
    winner = min(family_rows, key=lambda r: (float(r["mae"]), FAMILIES.index(r["family"])))["family"]
    check(winner == run["development_selected_family"], "Wrong development-selected family")
    check(all(float(row["reference"]) == float(row[winner]) for row in prediction.values()), "Wrong reference forecasts")

    reference = score(prediction, outer_truth, "reference")["mae"]
    evaluation = rows(folder / "feature_validation.csv")
    check(tuple(r["method"] for r in evaluation) == (*VARIANTS, *BASELINES), "Unexpected comparison rows")
    for row in evaluation:
        expected = score(prediction, outer_truth, row["method"])
        for metric, value in expected.items():
            close(row[metric], value, f"{row['method']} {metric}")
        close(row["delta_mae_vs_reference"], reference - expected["mae"], f"{row['method']} delta MAE")
    day_rows = rows(folder / "validation_by_day.csv")
    check({(int(r["target_day"]), r["variant"]) for r in day_rows} ==
          {(day, variant) for day in range(21, 26) for variant in VARIANTS} and len(day_rows) == 20,
          "Wrong by-day comparison rows")
    for row in day_rows:
        day_truth = {k: y for k, y in outer_truth.items() if k[1] == int(row["target_day"])}
        expected = score(prediction, day_truth, row["variant"])
        for metric, value in expected.items():
            close(row[metric], value, f"day {row['target_day']} {row['variant']} {metric}")
        close(row["delta_mae_vs_reference"], score(prediction, day_truth, "reference")["mae"] - expected["mae"],
              f"day {row['target_day']} {row['variant']} delta MAE")
    return {"status": "passed", "candidates": len(summary), "candidate_fold_metrics": len(detail),
            "inner_scored_keys": len(inner), "validation_forecast_keys": len(prediction),
            "validation_scored_keys": len(outer_truth), "by_day_rows": len(day_rows),
            "development_selected_family": winner, "mae_rmse_r2_and_deltas": "independently recalculated",
            "validation_target_days": [21, 25], "test_evaluation_performed": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    path = (HERE / "runs" / args.run_id).resolve()
    check(path.is_relative_to(HERE / "runs"), "Run directory must be inside 06_experiments/runs")
    result = verify(path)
    content = json.dumps(result, indent=2) + "\n"
    report = path / "verification.json"
    if report.exists():
        check(report.read_text(encoding="utf-8") == content, "Existing verification differs")
    else:
        report.write_text(content, encoding="utf-8", newline="\n")
    print(content, end="")
