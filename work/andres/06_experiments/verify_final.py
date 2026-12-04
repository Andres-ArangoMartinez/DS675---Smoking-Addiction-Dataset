"""Independently verify saved final forecasts, scores, and paired bootstrap intervals."""

import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import datetime

import numpy as np

from verify_development import (
    BASELINES, DATA, HERE, TARGET, VARIANTS, check, close, load_scores, rows, score, sha,
)


ROOT = HERE.parents[2]
METHODS = (*VARIANTS, "kaggle_ridge", *BASELINES)
META_COLUMNS = ("Participant_ID", "target_day", "origin_day")


def load_json(path):
    return json.loads(path.read_bytes())


def key_hash(keys):
    return hashlib.sha256(json.dumps(sorted(keys), ensure_ascii=False, separators=(",", ":"))
                          .encode("utf-8")).hexdigest()


def verify_metrics(saved, forecasts, truth, day):
    columns = {row["method"]: row for row in saved}
    check(len(saved) == len(METHODS) and columns.keys() == set(METHODS), f"Wrong methods on {day}")
    calculated = {method: score(forecasts, truth, method) for method in METHODS}
    for method, values in calculated.items():
        row = columns[method]
        check((int(row["forecast_rows"]), int(row["scored_rows"])) == (len(forecasts), len(truth)),
              f"Incorrect counts for {method} on {day}")
        for metric, value in values.items():
            close(row[metric], value, f"{method} {metric} on {day}")
    return calculated


def linear_percentile(values, fraction):
    ordered = sorted(values)
    position = (len(ordered) - 1) * fraction
    left, right = math.floor(position), math.ceil(position)
    return ordered[left] + (position - left) * (ordered[right] - ordered[left])


def verify_bootstrap(forecasts, truth):
    """Calculate absolute errors by scored row and count each row once per sampled copy."""
    profiles = defaultdict(list)
    for (participant, day), actual in truth.items():
        row = forecasts[participant, day]
        reference_error = abs(actual - float(row["reference"]))
        profiles[participant].append(tuple(reference_error - abs(actual - float(row[m])) for m in VARIANTS[1:]))
    grouped = [profiles[p] for p in sorted(profiles)]
    samples = [[] for _ in VARIANTS[1:]]
    rng = np.random.default_rng(42)
    n = len(grouped)
    for _ in range(2000):
        draws = Counter(rng.integers(0, n, size=n).tolist())
        weighted = [(change, copies) for i, copies in draws.items() for change in grouped[i]]
        denominator = sum(copies for _, copies in weighted)
        for i, sample in enumerate(samples):
            sample.append(math.fsum(change[i] * copies for change, copies in weighted) / denominator)
    return {name: (linear_percentile(sample, 0.025), linear_percentile(sample, 0.975))
            for name, sample in zip(VARIANTS[1:], samples)}


def verify(folder):
    frozen_path = folder / "frozen_config.json"
    forecast_record = folder / "forecast_record.json"
    forecast_file = folder / "tmp/forecasts.csv"
    test_path = folder / "test_manifest.json"
    config = load_json(frozen_path)
    issued = load_json(forecast_record)
    scored = load_json(folder / "score_record.json")
    manifest = load_json(test_path)
    dev_manifest = load_json(DATA / "manifest.json")
    test = folder / "tmp/data/test"
    check(config["stage"] == "frozen_before_test_preparation"
          and tuple(config["methods"]) == METHODS, "Unexpected frozen stage or method list")
    check(datetime.fromisoformat(config["frozen_at_utc"]) < datetime.fromisoformat(issued["saved_at_utc"])
          < datetime.fromisoformat(scored["scored_at_utc"]), "Stage timestamps out of order")
    check(sha(frozen_path) == issued["configuration_sha256"] == scored["configuration_sha256"]
          and sha(forecast_file) == issued["forecast_sha256"] == scored["forecast_sha256"]
          and sha(forecast_record) == scored["forecast_record_sha256"]
          and sha(test_path) == sha(test / "manifest.json")
          == issued["test_manifest_sha256"] == scored["test_manifest_sha256"], "Stage fingerprints disagree")
    check(sha(DATA / "manifest.json") == config["development_manifest_sha256"]
          and sha(ROOT / config["source_csv"]) == config["source_sha256"]
          == manifest["source_sha256"] == dev_manifest["source_sha256"], "Source or manifest changed")
    for fingerprints in ("code_and_protocol_sha256_utf8_lf", "development_evidence_sha256_utf8_lf"):
        for name, digest in config[fingerprints].items():
            check(sha(ROOT / name, text=True) == digest, f"Frozen evidence changed: {name}")
    for name, info in manifest["files"].items():
        check(sha(test / name) == info["sha256"], f"Test artifact changed: {name}")
    for name, digest in scored["output_sha256"].items():
        check(sha(folder / name) == digest, f"Score artifact changed: {name}")

    forecasts = load_scores(forecast_file)
    history = load_scores(test / "history_baselines.csv")
    team_features = load_scores(test / "features.csv")
    kaggle_features = load_scores(test / "kaggle_features.csv")
    scored_outcomes = load_scores(test / "targets.csv")
    truth = {k: float(row[TARGET]) for k, row in scored_outcomes.items()}
    check((len(forecasts), len(truth), len({pid for pid, _ in truth})) == (5000, 4930, 1000)
          and truth.keys() <= forecasts.keys() == history.keys() == team_features.keys() == kaggle_features.keys()
          and tuple(next(iter(forecasts.values()))) == (*META_COLUMNS, *METHODS), "Incorrect test cohort or schema")
    check(sha(test / "targets.csv") == scored["outcomes_sha256"]
          and key_hash(truth) == scored["scored_key_sha256"]
          and key_hash(forecasts) == issued["forecast_key_sha256"], "Incorrect cohort fingerprints")
    check(all(math.isfinite(value) and 0 <= value <= 10 for value in truth.values()), "Invalid observed score")

    check(sha(DATA / "targets.csv") == dev_manifest["files"]["targets.csv"]["sha256"], "Changed fitting outcomes")
    training = load_scores(DATA / "targets.csv")
    fit_keys = {k for k in training if 2 <= k[1] <= 25}
    check(len(fit_keys) == len(training) == 23721 and fit_keys.isdisjoint(forecasts)
          and key_hash(fit_keys) == issued["fitting_key_sha256"], "Incorrect fitting cohort")
    check(tuple(issued["fit_audits"]) == METHODS[:5], "Wrong models in fitting audit")
    for method, audit in issued["fit_audits"].items():
        check(audit["fit_rows"] == 23721 and audit["fit_key_sha256"] == issued["fitting_key_sha256"]
              and audit["preprocessing"]["warnings"] == [], f"Fit cohort or warnings for {method}")
        check(config["fitted_models"][method]["predictors"] == manifest["predictor_groups"][method],
              f"Predictor order mismatch for {method}")
    mean = math.fsum(float(training[k][TARGET]) for k in fit_keys) / len(fit_keys)
    for k, row in forecasts.items():
        check(k[0] and 26 <= k[1] <= 30 and all(int(table[k]["origin_day"]) == k[1] - 1
              for table in (forecasts, history, team_features, kaggle_features)), f"Incorrect cutoff at {k}")
        check(all(math.isfinite(float(row[method])) for method in METHODS), f"Nonfinite prediction at {k}")
        close(row["training_mean"], mean, f"Training mean at {k}")
        for method in BASELINES[1:]:
            close(row[method], float(history[k][method]), f"{method} at {k}")

    overall = verify_metrics(rows(folder / "test_metrics.csv"), forecasts, truth, "overall")
    daily_rows = rows(folder / "test_metrics_by_day.csv")
    check(len(daily_rows) == 5 * len(METHODS), "Unexpected number of daily metric rows")
    daily, counts = {}, {}
    for day in range(26, 31):
        day_forecasts = {k: row for k, row in forecasts.items() if k[1] == day}
        day_truth = {k: value for k, value in truth.items() if k[1] == day}
        daily[day] = verify_metrics([r for r in daily_rows if int(r["target_day"]) == day],
                                    day_forecasts, day_truth, day)
        count = len(day_truth)
        check(len(day_forecasts) == 1000 and manifest["counts"]["daily"][str(day)]["observed_targets"] == count,
              f"Wrong cohort count on day {day}")
        counts[day] = {"forecast_rows": len(day_forecasts), "shared_scored_rows": count}

    spec = config["scoring"]["bootstrap"]
    check((spec["draws"], spec["seed"], spec["percentiles"], spec["quantile_method"])
          == (2000, 42, [2.5, 97.5], "linear") and scored["bootstrap"] == spec, "Wrong bootstrap settings")
    intervals = verify_bootstrap(forecasts, truth)
    contrasts = rows(folder / "paired_mae_differences.csv")
    contrast_rows = {(row["period"], row["variant"]): row for row in contrasts}
    check(len(contrast_rows) == len(contrasts) == 18, "Incorrect number of distinct contrast rows")
    differences = []
    for period, metrics in (("overall", overall), *((str(day), values) for day, values in daily.items())):
        for method in VARIANTS[1:]:
            row = contrast_rows[period, method]
            delta = metrics["reference"]["mae"] - metrics[method]["mae"]
            close(row["delta_mae"], delta, f"Paired difference for {period} {method}")
            count = len(truth) if period == "overall" else counts[int(period)]["shared_scored_rows"]
            check(count == int(row["scored_rows"]), f"Wrong contrast count for {period} {method}")
            recalculated = {"period": period, "variant": method, "delta_mae": delta}
            if period == "overall":
                for field, bound in zip(("ci95_lower", "ci95_upper"), intervals[method]):
                    close(row[field], bound, f"{field} for {method}")
                    recalculated[field] = bound
            else:
                check(row["ci95_lower"] == row["ci95_upper"] == "", "Unexpected daily interval")
            differences.append(recalculated)

    return {
        "status": "passed", "absolute_tolerance": 1e-12, "forecast_sha256": issued["forecast_sha256"],
        "outcomes_sha256": scored["outcomes_sha256"], "scored_key_sha256": scored["scored_key_sha256"],
        "shared_scored_rows": len(truth), "forecast_rows_per_method": len(forecasts),
        "metrics_checked": len(METHODS) * 6 * 3, "mae_differences_checked": len(differences),
        "bootstrap_bounds_checked": 2 * len(intervals), "bootstrap_recalculation": "Row-level weighted sums",
        "daily_counts": counts, "overall_metrics": overall, "daily_metrics": daily, "paired_differences": differences,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    folder = (HERE / "runs" / parser.parse_args().run_id).resolve()
    check(folder.parent == HERE / "runs", "Run must be a direct child of 06_experiments/runs")
    result = verify(folder)
    path = folder / "verification.json"
    document = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if path.exists():
        check(path.read_text(encoding="utf-8") == document, "Existing independent results differ")
    else:
        path.write_text(document, encoding="utf-8", newline="\n")
    print("Verified 144 metric values, 18 paired differences, and six participant-bootstrap bounds.")
    print(f"All eight methods used {result['shared_scored_rows']:,} shared outcomes.")

