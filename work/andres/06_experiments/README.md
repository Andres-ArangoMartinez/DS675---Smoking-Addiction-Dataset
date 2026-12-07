# Andres's development and held-out experiments

This experiment follows the agreed next-day craving task and the approved development protocol. It compares 29 configurations across Ridge, Random Forest, and XGBoost on the reference predictors, then compares the four predictor variants within the family selected on development data. The [integrated report](../../../report/main.pdf) uses these completed experiments alongside Kate's held-out evaluation and Nahreg's development comparison. [Learning objective](../../../docs/learning_objective.md) · [Approved methodology](../04_methodology/propose_methodology.md) · [Course guidance and attribution](course_review.md)

See the [development findings](findings.md) for the model and predictor comparisons and the [independent check](runs/development_v1/verification.json) for the scored keys and reproducibility evidence.

## Frozen final evaluation

The [frozen-run guide](runs/final_20261203/README.md) documents the evaluation on days 26–30, with [5,000 original keyed forecasts](runs/final_20261203/forecasts.csv) and 4,930 common observed outcomes. It links the [score table](runs/final_20261203/test_metrics.csv), [paired contrasts](runs/final_20261203/paired_mae_differences.csv), [independent verification](runs/final_20261203/verification.json), and reproduction commands. [Kate's held-out evaluation](../../kate/evaluation/README.md) used the same test outcomes.

## AI-assisted exploratory model and feature sweep

The group agreed to explore AI-assisted model refinement. Andres directed the implementation and verification, and the run files are stored here for reproduction.

The [sweep report](runs/exploratory_sweep_20261203/review.md) compares refined grids, group ablations, backward elimination, permutation ranking, PCA, Lasso, Elastic Net, and XGBoost early stopping. The sweep starts from the published 23 predictors and three expanding folds. After ranking candidates by pooled inner MAE, it evaluates the frozen shortlist on days 21–25.

Use the pinned Python 3.14.4 environment below and a new run ID.

```powershell
& $expPython -B -X context_aware_warnings=1 work/andres/06_experiments/run_sweep.py --run-id sweep_reproduction
& $expPython -B work/andres/06_experiments/verify_sweep.py --run-id sweep_reproduction
```

The run records every configuration and input fingerprint in `run.json`, and reports the pooled ranking, fold MAEs, and days 21–25 comparison in CSV. `candidate_details.json` contains the exact fitted feature lists, PCA variance, Lasso and Elastic Net coefficient support, and early-stopping rounds. `selection_traces.json` records each backward elimination trial and permutation repeat. The verifier recomputes scores from keyed forecasts saved locally under `tmp/`.

## Shared versus individual Ridge models

The [participant comparison](runs/participant_ridge_20261203/review.md) compares a single shared Ridge with one Ridge per sampled participant and the historical-median baseline. It reports MAE per participant and gives each participant equal weight in the group means.

With the pinned environment below, reproduce the comparison using a new run ID.

```powershell
& $expPython -B work/andres/06_experiments/run_participant_ridge.py --run-id participant_ridge_reproduction
```

## Reproduce from the repository root

Use the [pinned reproduction checkout](../../../docs/evidence_review.md#repeat-the-checks) for the archived development and final runs and for reruns that use their manifests. The preparation verifier checks the original protocol fingerprint.

Use Python 3.14.4. The original run used Windows x64 and the pinned CPU environment. The command verifies the shared export with the preparation verifier and reads the development tables and features as published. [Dependencies](requirements.txt) · [Shared input manifest](../../../data/processed/next_day/development/manifest.json)

```powershell
python -m venv work/andres/06_experiments/.venv
$expPython = 'work/andres/06_experiments/.venv/Scripts/python.exe'
& $expPython -m pip install -r work/andres/06_experiments/requirements.txt
& $expPython -B work/andres/06_experiments/run_development.py --run-id development_reproduction
& $expPython -B work/andres/06_experiments/verify_development.py --run-id development_reproduction
```

Use a new run ID for each execution. The runner fits each pipeline on its own chronological fitting rows and chooses the best candidate per family by pooled MAE across the **9,888** scored inner-fold keys. Refits for family selection use target days 2–20. Family and feature-group validation uses **4,932** observed outcomes on days 21–25, with the same keys for every method. Each prediction uses information available at the end of the preceding day. The [frozen final evaluation](#frozen-final-evaluation) covers days 26–30.

## What each run records

| File | Evidence |
| --- | --- |
| `candidate_folds.csv` | Fitting and scoring counts, training MAE, held-out MAE, absolute-error totals, and warnings for 29 candidates across three folds. |
| `candidate_summary.csv`, `family_validation.csv` | Pooled MAE per candidate and the three selected reference models evaluated on days 21–25. |
| `feature_validation.csv`, `validation_by_day.csv` | Same-family comparisons on the four approved predictor groups. The overall table also includes the training mean, persistence, and historical median. A positive `delta_mae_vs_reference` is lower error than the profile-and-history reference. |
| `preprocessing_checks.json`, `run.json` | Checked fitting statistics, candidate order and selection, dependencies, seed and fingerprints. The fingerprints of text outputs follow UTF-8/LF. |
| `tmp/inner_predictions.csv`, `tmp/validation_predictions.csv` | Keyed forecasts regenerated on each local run. These larger files stay in the ignored `tmp/` directory. |
| `verification.json` | Independent arithmetic using the saved forecasts and the published outcome keys. Recreate the forecasts before running this check in a clean checkout. |

AI-assisted code and execution are attributed in the [course review](course_review.md). The [report](../../../report/README.md) discusses the approved test, the team sweep, the participant pilot, and [Nahreg's separate development comparison](../../nahreg/experiments/README.md).
