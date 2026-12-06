"""Build the Milestone 4 figures and held-out LaTeX tables from verified inputs."""

import argparse
import csv
import hashlib
import io
import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

import matplotlib as mpl
import numpy as np

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm


ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "work/andres/06_experiments/runs"
RUN = RUNS / "final_20261203"
SWEEP = RUNS / "exploratory_sweep_20261203"
PILOT = RUNS / "participant_ridge_20261203"
SOURCE = ROOT / "data/provenance_AI_assisted/sources.json"
KATE = ROOT / "work/kate/evaluation"
DAYS = (26, 27, 28, 29, 30)
METHODS = {
    "reference": "Ridge reference",
    "add_psychology": "Ridge + psychology",
    "add_habits": "Ridge + habits",
    "add_both": "Ridge + both groups",
    "kaggle_ridge": "Adapted Kaggle Ridge",
    "training_mean": "Training mean",
    "persistence": "Persistence",
    "historical_median": "Participant historical median",
}
VARIANTS = {"add_psychology": "Psychology", "add_habits": "Habits", "add_both": "Both"}
NAVY, TEAL, GOLD, GRAY = "#16324A", "#007B74", "#9A5815", "#526270"
STYLE = {
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "text.color": NAVY,
    "axes.labelcolor": NAVY,
    "axes.titlecolor": NAVY,
    "axes.titlesize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#9BAAB2",
    "xtick.color": GRAY,
    "ytick.color": GRAY,
    "legend.frameon": False,
    "pdf.fonttype": 42,
}


def csv_rows(path, expected_hash, *, canonical_lf=False):
    data = path.read_bytes()
    if canonical_lf:
        data = data.replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError(f"Fingerprint does not match the verified record: {path}")
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))


def training_pairs():
    spec = json.loads(SOURCE.read_bytes())["csv"]
    raw = csv_rows(ROOT / spec["path"], spec["sha256"])
    histories = defaultdict(dict)
    for row in raw:
        day = int(row["Day_Number"])
        value = row["Overall_Craving_Score"]
        if day <= 20 and value:
            histories[row["Participant_ID"]][day] = float(value)

    pooled, centered = [], []
    for values in histories.values():
        average = np.mean(list(values.values()))
        for day in range(1, 20):
            if day in values and day + 1 in values:
                first, second = values[day], values[day + 1]
                pooled.append((first, second))
                centered.append((first - average, second - average))

    raw_pairs, centered_pairs = np.asarray(pooled), np.asarray(centered)
    if raw_pairs.shape != (18600, 2):
        raise ValueError("Unexpected number of observed training-period pairs")
    return raw_pairs, centered_pairs


def save_pdf(figure, path, title):
    figure.savefig(path, metadata={"Title": title, "CreationDate": None, "ModDate": None})
    plt.close(figure)


def plot_training(path):
    raw, centered = training_pairs()
    extent = np.ceil(np.max(np.abs(centered)) * 2) / 2
    figure, axes = plt.subplots(1, 2, figsize=(6.5, 2.55), layout="constrained")
    densities = []
    for ax, values, title, limits, label in (
        (axes[0], raw, "(a) Observed scores", (0, 10), "score"),
        (axes[1], centered, "(b) Participant-centered scores", (-extent, extent), "deviation"),
    ):
        densities.append(ax.hexbin(*values.T, gridsize=28, mincnt=1, cmap="Blues", linewidths=0))
        r = np.corrcoef(values.T)[0, 1]
        ax.text(.04, .94, f"$r = {r:.3f}$", transform=ax.transAxes, ha="left", va="top",
                bbox={"facecolor": "white", "edgecolor": "#CDD9E0", "pad": 3})
        ax.set(title=title, xlim=limits, ylim=limits,
               xlabel=f"Day $t$ {label}", ylabel=f"Day $t+1$ {label}")
        ax.set_aspect("equal")
    norm = LogNorm(vmin=1, vmax=max(max(density.get_array()) for density in densities))
    for density in densities:
        density.set_norm(norm)
    figure.colorbar(densities[0], ax=axes, fraction=.038, pad=.02, label="Pairs per bin")
    save_pdf(figure, path, "Adjacent-day craving pairs in the training period")


def development_scores():
    sweep_record = json.loads((SWEEP / "run.json").read_bytes())
    sweep_rows = csv_rows(
        SWEEP / "validation.csv", sweep_record["output_sha256"]["validation.csv"], canonical_lf=True
    )
    selected = {
        row["method"]: row
        for row in sweep_rows
        if row["family"] == "ridge" or row["method"] == "historical_median"
    }
    if any(int(row["scored_rows"]) != 4932 for row in selected.values()):
        raise ValueError("Unexpected cohort in the exploratory sweep")
    sweep = [
        (label, float(selected[method]["validation_mae"]))
        for method, label in (
            ("historical_median", "Historical median"),
            ("ablation", "Ridge, 9 craving inputs"),
            ("current", "Ridge reference, 23"),
            ("pca", "Ridge + PCA"),
        )
    ]

    pilot_record = json.loads((PILOT / "run.json").read_bytes())
    pilot_rows = csv_rows(
        PILOT / "group_mae.csv", pilot_record["output_sha256"]["group_mae.csv"], canonical_lf=True
    )
    if len(pilot_rows) != 1 or (pilot_rows[0]["group"], pilot_rows[0]["participants"],
                                pilot_rows[0]["validation_rows"]) != ("first_5", "5", "25"):
        raise ValueError("Unexpected cohort in the participant-specific Ridge pilot")
    pilot = [
        (label, float(pilot_rows[0][method]))
        for method, label in (
            ("historical_median_mae", "Historical median"),
            ("shared_mae", "Shared Ridge"),
            ("individual_mae", "Individual Ridge"),
        )
    ]
    return sweep, pilot


def plot_development_scores(ax, entries, title, context, ticks, limits, decimals):
    for y, (label, mae) in enumerate(entries):
        median = label == "Historical median"
        ax.plot(mae, y, marker="D" if median else "o", color=TEAL if median else NAVY, markersize=4)
        ax.annotate(f"{mae:.{decimals}f}", (mae, y), xytext=(5, 0), textcoords="offset points",
                    va="center", fontsize=7.6)
    ax.set_title(f"{title}\n{context}", fontsize=9.1, linespacing=1.35)
    ax.set(xlabel="Validation MAE (score points)", xticks=ticks, xlim=limits,
           ylim=(len(entries) - .55, -.55), yticks=range(len(entries)),
           yticklabels=[label for label, _ in entries])
    ax.tick_params(axis="y", labelsize=7.7)
    ax.grid(axis="x", color="#DEE7EB", linewidth=.7)


def plot_comparisons(path, daily, differences, sweep, pilot):
    figure, ((left, right), (sweep_ax, pilot_ax)) = plt.subplots(
        2, 2, figsize=(6.5, 4.18), width_ratios=(1.04, 1), layout="constrained"
    )
    for method, color, marker, label in (
        ("reference", NAVY, "o", "Ridge reference"),
        ("kaggle_ridge", GOLD, "s", "Adapted Kaggle Ridge"),
        ("historical_median", TEAL, "D", "Historical median"),
    ):
        left.plot(DAYS, [float(daily[day, method]["mae"]) for day in DAYS],
                  color=color, marker=marker, markersize=4, linewidth=1.35, label=label)
    left.set(title="(a) Daily test error", xticks=DAYS, xlabel="Target day",
             ylabel="MAE (craving-score points)", ylim=(.498, .563))
    left.grid(axis="y", color="#DEE7EB", linewidth=.7)
    left.legend(loc="upper left", fontsize=7.4, handlelength=1.7, labelspacing=.25)

    right.axvline(0, color=GRAY, linestyle="--", linewidth=.9)
    for i, variant in enumerate(VARIANTS):
        entry = differences["overall", variant]
        change, low, high = (1000 * float(entry[field]) for field in ("delta_mae", "ci95_lower", "ci95_upper"))
        right.errorbar(change, i, xerr=[[change - low], [high - change]], fmt="o", markersize=4,
                       color=TEAL, capsize=3, linewidth=1.35)
    right.set(title="(b) Pooled test MAE change", yticks=range(len(VARIANTS)),
              yticklabels=list(VARIANTS.values()), xlabel=r"MAE reduction ($10^{-3}$ points)",
              xlim=(-1.65, 2.02), ylim=(2.55, -.55), xticks=(-1, 0, 1, 2))
    right.grid(axis="x", color="#DEE7EB", linewidth=.7)
    plot_development_scores(
        sweep_ax, sweep, "(c) AI-assisted exploratory sweep",
        "Days 21-25 | 4,932 outcomes", (.50, .52, .54, .56), (.497, .577), 6,
    )
    plot_development_scores(
        pilot_ax, pilot, "(d) Individual Ridge pilot",
        "Days 21-25 | 5 IDs, 25 rows", (.5, .7, .9), (.48, 1.05), 4,
    )
    save_pdf(figure, path, "Frozen test and complementary development comparisons")


def write_metrics(path, metrics):
    lines = [r"\begin{tabular}{@{}lrrr@{}}", r"\toprule",
             r"Forecast method & MAE & RMSE & $R^2$ \\", r"\midrule"]
    for method, label in METHODS.items():
        values = [f"{float(metrics[method][key]):.6f}" for key in ("mae", "rmse", "r2")]
        if method == "historical_median":
            label = rf"\textbf{{{label}}}"
            values = [rf"\textbf{{{value}}}" for value in values]
        else:
            values = ["$" + value + "$" if value.startswith("-") else value for value in values]
        lines.append(" & ".join([label, *values]) + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def write_differences(path, differences):
    lines = [r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule",
             r"Target day & Scored & Psychology & Habits & Both \\", r"\midrule"]
    for period in (*map(str, DAYS), "overall"):
        entries = [differences[period, variant] for variant in VARIANTS]
        label = r"\textbf{Overall}" if period == "overall" else period
        count = f"{int(entries[0]['scored_rows']):,}"
        effects = ["$" + f"{float(entry['delta_mae']):+.6f}" + "$" for entry in entries]
        lines.append(" & ".join([label, count, *effects]) + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")



def keyed(rows, field, expected):
    keyed_rows = {row[field]: row for row in rows}
    if len(keyed_rows) != len(rows) or set(keyed_rows) != set(expected):
        raise ValueError(f"Unexpected or duplicate {field} values")
    return keyed_rows


def recorded_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write_paired_tables(tables, andres_metrics, andres_contrasts):
    fit_models = tuple(METHODS)[:5]
    record = json.loads((RUN / "forecast_record.json").read_bytes())
    andres_fit = record["fit_audits"]
    kate_fit = keyed(recorded_rows(KATE / "final_fit_log.csv"), "method", fit_models)
    kate_metrics = keyed([row for row in recorded_rows(KATE / "test_metrics.csv")
                          if row["day"] == "overall"], "method", METHODS)
    kate_bootstrap = keyed(recorded_rows(KATE / "test_bootstrap.csv"), "variant", VARIANTS)
    if (set(andres_fit) != set(fit_models)
            or record["fitting_rows"] != 23721
            or any(int(andres_fit[key]["fit_rows"]) != 23721
                   or int(kate_fit[key]["fit_rows"]) != 23721 for key in fit_models)
            or any(int(andres_metrics[key]["scored_rows"]) != 4930
                   or int(kate_metrics[key]["n"]) != 4930 for key in METHODS)):
        raise ValueError("Held-out tables require the recorded fitting and scoring cohorts")

    metrics = [
        r"\begin{tabular}{@{}lrrrrrrrr@{}}\toprule",
        r" & \multicolumn{4}{c}{Andres} & \multicolumn{4}{c}{Kate} \\",
        r"\cmidrule(lr){2-5}\cmidrule(l){6-9}",
        r"Method & \href{\andresfiturl}{Fit MAE} & Test MAE & RMSE & $R^2$"
        r" & \href{\katefiturl}{Fit MAE} & Test MAE & RMSE & $R^2$ \\",
        r"\midrule",
    ]
    names = ("Reference Ridge", "Add psychology", "Add habits", "Add both",
             "Adapted Kaggle Ridge", "Training mean", "Persistence", "Historical median")
    for method, label in zip(METHODS, names, strict=True):
        cells = [label]
        for fit, scores, fit_field, fields in (
            (andres_fit, andres_metrics, "training_mae", ("mae", "rmse", "r2")),
            (kate_fit, kate_metrics, "train_MAE", ("MAE", "RMSE", "R2")),
        ):
            cells.append(f"{float(fit[method][fit_field]):.6f}" if method in fit else "--")
            for field in fields:
                value = f"{float(scores[method][field]):.6f}"
                if method == "historical_median":
                    value = rf"\textbf{{{value}}}"
                elif value.startswith("-"):
                    value = "$" + value + "$"
                cells.append(value)
        metrics.append(" & ".join(cells) + r" \\")

    contrasts = [
        r"\begin{tabular}{@{}lrrrr@{}}\toprule",
        r" & \multicolumn{2}{c}{Andres} & \multicolumn{2}{c}{Kate} \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r"Added predictors & $\Delta$MAE & 95\% interval & $\Delta$MAE & 95\% interval \\",
        r"\midrule",
    ]
    for variant, label in VARIANTS.items():
        a = andres_contrasts["overall", variant]
        k = kate_bootstrap[variant]
        if int(a["scored_rows"]) != 4930:
            raise ValueError("Contrast cohort differs from the primary test cohort")
        cells = [label]
        for row, fields in ((a, ("delta_mae", "ci95_lower", "ci95_upper")),
                            (k, ("delta_MAE", "lower", "upper"))):
            delta, lower, upper = (Decimal(row[field]) * 1000 for field in fields)
            if not lower <= delta <= upper:
                raise ValueError(f"Invalid confidence interval for {variant}")
            cells.extend((rf"\({delta:+.6f}\)", rf"\([{lower:+.6f},\,{upper:+.6f}]\)"))
        contrasts.append(" & ".join(cells) + r" \\")

    for name, lines in (("milestone4_paired_test_metrics.tex", metrics),
                        ("milestone4_paired_test_contrasts.tex", contrasts)):
        lines.extend([r"\bottomrule", r"\end{tabular}"])
        (tables / name).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def build(output):
    record = json.loads((RUN / "score_record.json").read_bytes())
    hashes = record["output_sha256"]
    metrics, daily, differences = (
        csv_rows(RUN / name, hashes[name], canonical_lf=True)
        for name in ("test_metrics.csv", "test_metrics_by_day.csv", "paired_mae_differences.csv")
    )
    metrics = keyed(metrics, "method", METHODS)
    daily = {(int(row["target_day"]), row["method"]): row for row in daily}
    differences = {(row["period"], row["variant"]): row for row in differences}
    figures, tables = output / "figures", output / "tables"
    figures.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    with mpl.rc_context(STYLE):
        plot_training(figures / "milestone4_training_pairs.pdf")
        plot_comparisons(figures / "milestone4_heldout_comparison.pdf", daily, differences,
                         *development_scores())
    write_metrics(tables / "milestone4_test_metrics.tex", metrics)
    write_differences(tables / "milestone4_test_differences.tex", differences)
    write_paired_tables(tables, metrics, differences)
    print(f"Generated two figures and four tables from verified inputs under {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results",
                        help="Write figures/ and tables/ under this directory.")
    build(parser.parse_args().output_dir)
