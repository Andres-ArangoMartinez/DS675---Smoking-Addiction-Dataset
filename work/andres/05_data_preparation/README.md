# Data preparation for the next-day forecast

This step builds the working tables for the supervised regression experiment. Each forecast is identified by `(Participant_ID, target_day)` and uses measurements through `origin_day = target_day - 1`. The [approved methodology](../04_methodology/propose_methodology.md) defines the predictor groups, folds, and evaluation. The [source record](../../../data/provenance_AI_assisted/sources.json) identifies the Kaggle CSV and its SHA-256.

## Generate the development tables

The current checkout contains the published seven-file development export for model runs. To regenerate and verify the archived export, use the [pinned reproduction checkout](../../../docs/evidence_review.md#repeat-the-checks) before running the commands or notebook. The verifier checks the original protocol fingerprint.

Run from the repository root with the [tracked CSV](../../../data/raw/Nicotine_Craving_Anxiety_Dynamics_30Days.csv) in place. The generator uses the standard library and supports Python 3.10 or later. Use Python 3.14.4 with the versions in [requirements.txt](requirements.txt) to reproduce the verified export and execute the verifier and notebook. The manifest records the Python version. Use a fresh output directory when comparing runs across interpreter versions.

```powershell
python -m pip install -r work/andres/05_data_preparation/requirements.txt
python work/andres/05_data_preparation/prepare.py
python work/andres/05_data_preparation/verify_preparation.py
python -m unittest discover -s work/andres/05_data_preparation -v
```

[prepare.py](prepare.py) checks the source SHA-256, the CSV structure and types, and the unique participant–day keys before building histories. The development stage uses data through day 25. Use the verified tables under [`data/processed/next_day/development/`](../../../data/processed/next_day/development/) for all team experiments in this stage. The generator creates the export if it is missing and verifies an identical export on rerun. Save new verification runs to a separate directory.

| File | Use |
| --- | --- |
| `features.csv` | Forecast keys, origin days, and the 34 raw or engineered predictors for the four team variants. |
| `targets.csv` | The observed target on the forecast day, using the same key. Rows with a missing outcome are excluded from fitting and scoring. |
| `fold_memberships.csv` | One row per fold, role, and key. Roles are `fit` and `validation`. The same key can appear in different folds. |
| `history_baselines.csv` | The participant's last observed score and historical median through the forecast origin. |
| `kaggle_features.csv` | The 49 inputs for the adapted Kaggle Ridge, on the same forecastable keys. |
| `manifest.json` | Source and export byte hashes, normalized UTF-8/LF fingerprints of the preparation script and approved protocol, column types, predictor lists, date ranges, and counts. |
| `training_quality.json` | Numeric bounds and quartiles, category counts, and missingness by target day for forecastable rows in days 2–20. |

## Verify a fresh export

**Verified on December 3, 2026.** A clean export and the notebook produced seven byte-identical development files on Python 3.14.4. The independent verifier matched 23,990 forecast keys, 23,721 observed outcomes, and 9,888 distinct inner validation scoring keys. All seven preparation tests passed, including the synthetic checks for the test stage. [Source revision used for the run](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/tree/9d45a246e25862866d0e0cae20871b7d6681145b/work/andres/05_data_preparation)

[verify_preparation.py](verify_preparation.py) reads the protocol's predictor-group rows and fold definitions, then reconstructs the tables from the raw CSV with pandas. It checks each value and key against the export, including the exact-day lags, participant-specific windows, shifted outcomes, historical baselines, and Kaggle feature formulas. It also checks the file hashes, date ranges, cohort and fold counts, and training summaries. Choose an unused output root to verify a fresh export in a separate folder.

```powershell
python work/andres/05_data_preparation/prepare.py --output-root tmp/preparation_check
python work/andres/05_data_preparation/verify_preparation.py --directory tmp/preparation_check/development
```

## Use the tables for training

Open [prepare_development.ipynb](prepare_development.ipynb) in Jupyter. It generates and independently verifies the development export, loads the keyed tables, and demonstrates fitting a separate preprocessor in each fold. The CSV preview, scaling, and explicit `X`/`y` selection adapt `regression_lab.ipynb` (one-based cells 4, 12, and 24, respectively). The pipeline and fold loop adapt `gridsearch.ipynb` (cells 12 and 15). These local DS675 course notebooks in `ML NJIT/Notebooks` are attribution references. The adapted workflow uses chronological keys and learns preprocessing from the fitting rows.

With the pinned dependencies installed, you can also execute the notebook from the repository root with Python:

```powershell
@'
from nbclient import NotebookClient
import nbformat

notebook = nbformat.read("work/andres/05_data_preparation/prepare_development.ipynb", as_version=4)
NotebookClient(notebook, kernel_name="python3", timeout=150).execute()
'@ | python -
```

Select the model's ordered predictor list from the manifest. Read `Participant_ID` as text and join by participant and target day. For an inner fold, use its `fit` membership to select one predictor row and one observed target per key. Fit any imputer, encoder, scaler, and estimator on those rows. Missing predictors remain blank in the exported tables so preprocessing can learn from each fitting block independently.

For validation, generate predictions for the forecastable rows in the fold's date block. Join those predictions to the observed outcomes and check that the scored keys match the fold's `validation` membership. The notebook retains the fitting, forecast, and scoring keys and checks fitted numeric statistics, categorical modes and vocabularies, and missingness indicators. It also tests that a validation-only category produces zeros for that field's indicators.

| Fold | Fitting target days | Fitting rows | Validation target days | Scored rows |
| --- | --- | ---: | --- | ---: |
| 1 | 2–10 | 8,901 | 11–13 | 2,964 |
| 2 | 2–13 | 11,865 | 14–16 | 2,960 |
| 3 | 2–16 | 14,825 | 17–20 | 3,964 |

Days 2–20 contain **18,990 forecastable rows** and **18,789 observed outcomes**. Days 21–25 contain **5,000 forecastable rows** and **4,932 observed outcomes** for model-family validation. The three inner validation blocks have **9,888 distinct scoring keys**.

The tests cover exact lags with missing data, a zero outcome, participant boundaries, invariance to future data, fold membership, and repeatable output. The test-stage unit check uses synthetic data to confirm that an observation from day 26 can enter the forecast for day 27.

| Methodology check | Evidence in this step |
| --- | --- |
| Cohort and data organization (§§1–2) | The verifier compares the expected schemas, key uniqueness, source fingerprints, cohort counts, and shifted observed outcomes. |
| Temporal features and folds (§§2–3) | The verifier reconstructs the history windows and fold memberships. Unit tests perturb later values and check separate participant histories. |
| Fitting-only preprocessing (§§2–3) | The notebook recalculates the fitted statistics and checks how the fitted transforms handle a validation-only category and missing value. |
| Comparable Kaggle inputs (§4) | The verifier rebuilds the 49 predictors and checks that the adapted benchmark uses the same forecast keys. |

Use these verified tables for the trial fits and comparisons in the [execution record](../../../docs/work_plan.md). Record the shared manifest revision or hash alongside predictions and metrics.

## Prepare the final test after model selection

Once the model, settings, and evaluation rules are frozen, generate the separate files for target days 26–30.

```powershell
python work/andres/05_data_preparation/prepare.py --stage test
python work/andres/05_data_preparation/verify_preparation.py --stage test
```

The test stage writes to the local, Git-ignored `data/processed/next_day/test/` directory. The verifier reconstructs its predictors and outcomes from the source and checks the expected 5,000 forecast keys and 4,930 scoring keys. Save the keyed forecasts before joining the observed targets for scoring. See the [final evaluation procedure](../04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence).
