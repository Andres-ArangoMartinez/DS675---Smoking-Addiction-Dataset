# Milestone 4 methodology

## Agreed prediction task

At the end of day *t*, predict `Overall_Craving_Score` on day *t + 1* for a previously observed simulated participant. Compare a model using the participant's profile and recent craving and nicotine-use history with three variants that add today's psychological measurements, daily habits, or both. [Learning objective](learning_objective.md) · [Decision log](decisions.md)

Kate Sazonova proposed the target, feature-group comparison, model families, and chronological day boundaries in Milestone 2. Page 3 discusses an evaluation scenario for new participants. The agreed task concerns the later days of previously observed participants, so the approved protocol follows the chronological split on page 14. [Milestone 2, p. 3](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=3) · [Milestone 2, pp. 13–14](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## Approved experimental protocol

The team approved the [detailed methodology](../work/andres/04_methodology/propose_methodology.md) and is executing it using the [shared development tables](../data/processed/next_day/development/).

| Stage | Approved procedure |
| --- | --- |
| [Forecast cohort and split](../work/andres/04_methodology/propose_methodology.md#1-forecast-cohort-and-chronological-split) | Use Kaggle version 1. Day 1 supplies history, with target days 2–20 for training, 21–25 for validation, and 26–30 for final testing. Use common eligible participant–day rows. |
| [Data organization and preprocessing](../work/andres/04_methodology/propose_methodology.md#2-data-organization-predictors-and-preprocessing) | Use the shared tables keyed by participant and target day, with separate predictors and observed outcomes. Select rows by fold membership. Fit imputation, encoding, and Ridge scaling on each fold's fitting rows. |
| [Trial fits and checks](../work/andres/04_methodology/propose_methodology.md#training-checks) | Run one Ridge, Random Forest, and XGBoost candidate on the reference predictors in fold 1. Check 8,901 fitting rows, 3,000 finite forecasts, and 2,964 scored keys. Recalculate MAE from keyed predictions. |
| [Tuning and family selection](../work/andres/04_methodology/propose_methodology.md#models-and-hyperparameter-selection) | Tune on the reference predictors using three expanding-window folds within days 2–20. Rank by pooled MAE over 9,888 scored rows. Refit each family's selected candidate on days 2–20 and select the family by its reference MAE on days 21–25. |
| [Feature comparisons](../work/andres/04_methodology/propose_methodology.md#3-model-selection-and-feature-comparisons) | Apply the selected settings to all four variants. Fit on days 2–20 and score on the same 4,932 observed outcomes on days 21–25. |
| [Kaggle comparison](../work/andres/04_methodology/propose_methodology.md#4-kaggle-comparison-under-the-same-forecast-protocol) | Use the 49 cutoff-aligned inputs for Nugroho's fixed `Ridge(alpha=1)` and the same final fitting and scoring keys as the four team variants. |
| [Final evaluation and evidence](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) | Freeze the settings and scoring rules, then refit on days 2–25 and use the separate export to evaluate days 26–30. Score the training mean, persistence, and historical median on the same keys. Report MAE, RMSE, R², and paired participant-level intervals for the changes in MAE. |

## Comparison with Kaggle work

Rizki Surya Nugroho's versioned *Time-Series Forecasting* notebook is the direct reference for the same dataset and craving outcome. Its original fitted models use target-day predictors, so report the original scores in their own evaluation context. The approved protocol uses the next-day Ridge adaptation as its matched benchmark. Kate's second review, *Smoking Addiction Insights*, concerns a different regression target and informs the background. [Source and version evidence](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) · [Milestone 2, p. 9](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=9)

## Implementation and evidence

**Verified development preparation.** Andres's export builds the chronological cohorts, cutoff-safe predictors, observed outcomes, fold memberships, two history baselines, and 49 inputs for the adapted Kaggle Ridge. Days 2–20 contain 18,990 forecastable keys and 18,789 observed outcomes. Days 21–25 contain 5,000 forecastable keys and 4,932 observed outcomes. The three inner validation blocks contain 9,888 distinct scoring keys. The independent verifier reconstructs the exports from the pinned CSV and approved protocol. The notebook demonstrates learning the reference predictors' preprocessing parameters from each inner fold's fitting rows. [Shared manifest](../data/processed/next_day/development/manifest.json) · [Preparation and verification guide](../work/andres/05_data_preparation/README.md) · [Notebook](../work/andres/05_data_preparation/prepare_development.ipynb)

**Execution underway.** The next evidence to record is the fold 1 trial fits. Model metrics and final-test results are pending. Use the [work plan](work_plan.md) for the execution order and the [experiment template](experiment_template.md) to record each run against the shared data manifest.
