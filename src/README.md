# Shared forecasting code

## Milestone 4 report assets

Use [build_milestone4_assets.py](build_milestone4_assets.py) with the [pinned report dependencies](requirements-report.txt) to regenerate the figures and tables. The script reads the verified raw CSV and held-out score files. The [report guide](../report/README.md#regenerate-the-figures-and-tables) gives the commands, and the [final run record](../work/andres/06_experiments/runs/final_20261203/README.md) documents how to regenerate the forecasts and metrics.

**Verified development preparation.** Use Andres's [generator](../work/andres/05_data_preparation/prepare.py) and [independent verifier](../work/andres/05_data_preparation/verify_preparation.py) in their existing location. The [preparation guide](../work/andres/05_data_preparation/README.md) gives the commands, dependencies, table schema, and cohort counts.

## Run the first validation fold

From the repository root, use Python 3.14.4 and the [pinned modeling dependencies](requirements.txt). The trial runs on the CPU and uses the smaller official XGBoost CPU package on supported platforms. These PowerShell commands create a local environment and execute the trial. [XGBoost installation guide](https://xgboost.readthedocs.io/en/stable/install.html#minimal-installation-cpu-only)

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r src/requirements.txt
.\.venv\Scripts\python -m src.run_fold1_trial --output tmp/fold1-trial
```

The command verifies the [shared development tables](../data/processed/next_day/development/) before fitting. It fits one Ridge, Random Forest, and XGBoost candidate using the 23 reference predictors and the first candidate in each approved tuning order. It fits imputation, encoding, scaling where applicable, and the model on target days 2–10. It generates forecasts for target days 11–13 and recomputes MAE by joining the saved forecast keys to the observed outcomes. Each model should have **8,901 fitting rows, 3,000 forecasts, and 2,964 scored rows**. [Approved training checks](../work/andres/04_methodology/propose_methodology.md#training-checks)

Choose a new output directory for each run. The command writes `predictions.csv`, `fit_keys.csv`, `scoring_keys.csv`, `metrics.csv`, and `run.json` with settings, package versions, and hashes. The trial verifies one candidate per family on one fold. Full tuning, family selection, feature-group comparisons, and final testing follow the [work plan](../docs/work_plan.md).

The input dataset has separate checks. The [provenance verifier](../data/provenance_AI_assisted/README.md) verifies source and file identity. The [statistical audit](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) reproduces descriptive measurements and contains its own dependency file.
