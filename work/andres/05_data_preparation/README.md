# Data preparation for the next-day forecast

This step builds the working tables for the supervised regression experiment. Each forecast is identified by `(Participant_ID, target_day)` and uses measurements through `origin_day = target_day - 1`. The [methodology proposal](../04_methodology/propose_methodology.md) defines the predictor groups, folds, and evaluation. The [source record](../../../data/provenance_AI_assisted/sources.json) identifies the Kaggle CSV and its SHA-256.

## Generate the development tables

Run from the repository root using Python 3.10 or later. The preparation uses the standard library.

```powershell
python work/andres/05_data_preparation/prepare.py
python work/andres/05_data_preparation/verify_preparation.py
python -m unittest discover -s work/andres/05_data_preparation -v
```

[prepare.py](prepare.py) checks the source SHA-256, the CSV structure and types, and the unique participant–day keys before building histories. The development stage uses data through day 25 and writes to `data/processed/next_day/development/`. Generated data stay local under the repository's ignore rules. A rerun verifies an identical output directory.

The verifier and notebook use the versions in [requirements.txt](requirements.txt), tested with Python 3.14.4. Install these in your project environment with `python -m pip install -r work/andres/05_data_preparation/requirements.txt`.

| File | Use |
| --- | --- |
| `features.csv` | Forecast keys, origin days, and the 34 raw or engineered predictors for the four team variants. |
| `targets.csv` | The observed target on the forecast day, using the same key. Rows with a missing outcome are excluded from fitting and scoring. |
| `fold_memberships.csv` | One row per fold, role, and key. Roles are `fit` and `validation`. The same key can appear in different folds. |
| `history_baselines.csv` | The participant's last observed score and historical median through the forecast origin. |
| `kaggle_features.csv` | The 49 inputs for the adapted Kaggle Ridge, on the same forecastable keys. |
| `manifest.json` | Source and export byte hashes, normalized UTF-8/LF fingerprints of the preparation script and proposal, column types, predictor lists, date ranges, and counts. |
| `training_quality.json` | Numeric bounds and quartiles, category counts, and missingness by target day for forecastable rows in days 2–20. |

## Verify a fresh export

[verify_preparation.py](verify_preparation.py) reads the proposal's predictor-group rows and fold definitions, then reconstructs the tables from the raw CSV with pandas. It checks each value and key against the export, including the exact-day lags, participant-specific windows, shifted outcomes, historical baselines, and Kaggle feature formulas. It also checks the file hashes, date ranges, cohort and fold counts, and training summaries. A fresh export can be verified in a separate folder.

```powershell
python work/andres/05_data_preparation/prepare.py --output-root tmp/preparation_check
python work/andres/05_data_preparation/verify_preparation.py --directory tmp/preparation_check/development
```

## Use the tables for training

Open [prepare_development.ipynb](prepare_development.ipynb) in Jupyter. It generates and independently verifies the development export, loads the keyed tables, and demonstrates fitting a separate preprocessor in each fold. The CSV inspection and `X`/`y` selection adapt `regression_lab.ipynb` (cells 4, 12, and 24). The pipeline and fold loop adapt `gridsearch.ipynb` (cells 12 and 15). Both references are in `ML NJIT/Notebooks`. The adaptations use chronological keys and learn preprocessing only from the fitting rows.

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

The trial fits and performance comparisons described in the proposal belong to the modeling stage. The preparation checks cover the data and transformations that feed those runs.

## Prepare the final test after model selection

Once the model, settings, and evaluation rules are frozen, generate the separate files for target days 26–30.

```powershell
python work/andres/05_data_preparation/prepare.py --stage test
python work/andres/05_data_preparation/verify_preparation.py --stage test
```

The test stage writes to `data/processed/next_day/test/`. The verifier reconstructs its predictors and outcomes from the source and checks the expected 5,000 forecast keys and 4,930 scoring keys. Save the keyed forecasts before joining the observed targets for scoring. See the [final evaluation procedure](../04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence).
