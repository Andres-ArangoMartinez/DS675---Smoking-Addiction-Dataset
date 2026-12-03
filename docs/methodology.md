# Milestone 4 methodology

## Agreed prediction task

At the end of day *t*, predict `Overall_Craving_Score` on day *t + 1* for a previously observed simulated participant. Compare a model using the participant's profile and recent craving and nicotine-use history with three variants that add today's psychological measurements, daily habits, or both. [Learning objective](learning_objective.md) · [Decision log](decisions.md)

Kate Sazonova proposed the target, feature-group comparison, model families, and chronological day boundaries in Milestone 2. Page 3 discusses an evaluation scenario for new participants. The agreed task concerns the later days of previously observed participants, so the current proposal follows the chronological split on page 14. [Milestone 2, p. 3](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=3) · [Milestone 2, pp. 13–14](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## Proposed experimental protocol

The [current methodology proposal](../work/andres/04_methodology/propose_methodology.md) specifies the data layout, fitting and scoring cohorts, predictor definitions, tuning, training checks, and final test.

| Part of the experiment | Proposed approach |
| --- | --- |
| [Forecast cohort and split](../work/andres/04_methodology/propose_methodology.md#1-forecast-cohort-and-chronological-split) | Use Kaggle version 1. Day 1 supplies history, with target days 2–20 for training, 21–25 for validation, and 26–30 for final testing. Use common eligible participant–day rows. |
| [Data organization and preprocessing](../work/andres/04_methodology/propose_methodology.md#2-data-organization-predictors-and-preprocessing) | Keep separate development and test tables for predictors and observed outcomes keyed by participant and target day. The fold membership table references development rows. Fit imputation, encoding, and Ridge scaling within each fold. |
| [Model selection and feature comparisons](../work/andres/04_methodology/propose_methodology.md#3-model-selection-and-feature-comparisons) | Tune on three expanding-window folds within days 2–20 using pooled MAE over 9,888 held-out rows. Select one family on days 21–25 and use its settings across the four feature variants. [Runnable fold example](../work/andres/04_methodology/propose_methodology.md#building-the-fold-memberships) |
| [Training checks](../work/andres/04_methodology/propose_methodology.md#training-checks) | Verify keys, dates, history windows, and fitting-only preprocessing. Run a trial fit in fold 1 before tuning, then require complete, finite predictions on the expected keys and recalculate the errors. |
| [Kaggle comparison](../work/andres/04_methodology/propose_methodology.md#4-kaggle-comparison-under-the-same-forecast-protocol) | Align the predictor blocks from Nugroho's fixed Ridge to the end of the preceding day and apply the same fitting and scoring rules as the team variants. |
| [Final evaluation and evidence](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) | Compare with the training mean, persistence, and the participant's historical median. Report MAE, RMSE, R², and paired participant-level intervals for the changes in MAE. |

## Comparison with Kaggle work

Rizki Surya Nugroho's versioned *Time-Series Forecasting* notebook is the direct reference for the same dataset and craving outcome. Its original fitted models use target-day predictors, so report the original scores in their own evaluation context. The proposed next-day adaptation provides the matched benchmark. Kate's second review, *Smoking Addiction Insights*, concerns a different regression target and informs the background. [Source and version evidence](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) · [Milestone 2, p. 9](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=9)

## Implementation and evidence

The prediction task is agreed. The feature definitions, tuning plan, and reference adaptation are proposed for team review. The shared forecasting implementation and model results are pending. Record consequential protocol choices in the [decision log](decisions.md), link each actual run through the [experiment template](experiment_template.md), and report performance within the synthetic cohort and observed days. Use the [dataset audit](../data/README.md) as preparation evidence and the [rubric](Rubric.md) to check the final report.
