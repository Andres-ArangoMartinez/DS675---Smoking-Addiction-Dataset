# Milestone 4 methodology

## Agreed prediction task

At the end of day *t*, predict `Overall_Craving_Score` on day *t + 1* for a previously observed simulated participant. Compare a model using the participant's profile and recent craving and nicotine-use history with three variants that add today's psychological measurements, daily habits, or both. [Learning objective](learning_objective.md) · [Decision log](decisions.md)

Kate Sazonova proposed the target, feature-group comparison, model families, and chronological day boundaries in Milestone 2. Page 3 discusses an evaluation scenario for new participants. The agreed task concerns the later days of previously observed participants, so the current proposal follows the chronological split on page 14. [Milestone 2, p. 3](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=3) · [Milestone 2, pp. 13–14](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## Proposed experimental protocol

The [current methodology proposal](../work/andres/04_methodology/propose_methodology.md) is the detailed specification for review. It defines the fitting and scoring cohorts, exact predictor columns, history windows, missing-data handling, tuning, and test evaluation. The following links point to each decision in context.

| Part of the experiment | Proposed approach |
| --- | --- |
| [Forecast cohort and split](../work/andres/04_methodology/propose_methodology.md#1-forecast-cohort-and-chronological-split) | Use Kaggle version 1. Day 1 supplies history, with target days 2–20 for training, 21–25 for validation, and 26–30 for final testing. Use common eligible participant–day rows. |
| [Predictors and preprocessing](../work/andres/04_methodology/propose_methodology.md#2-predictors-and-preprocessing) | Align inputs through day *t* with the target on day *t + 1*. Fit preprocessing on fitting rows only. |
| [Model selection and feature comparisons](../work/andres/04_methodology/propose_methodology.md#3-model-selection-and-feature-comparisons) | Use expanding-window folds to tune Ridge, Random Forest, and XGBoost on the reference predictors. Select one family on chronological validation and use its settings across the four feature variants. |
| [Kaggle comparison](../work/andres/04_methodology/propose_methodology.md#4-kaggle-comparison-under-the-same-forecast-protocol) | Adapt Nugroho's fixed Ridge to the team's one-day horizon, fitting and scoring rows, and metrics. |
| [Final evaluation and evidence](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) | Compare with the training mean and persistence. Report MAE, RMSE, R², and paired participant-level intervals for the differences in MAE between feature sets. |

## Comparison with Kaggle work

Rizki Surya Nugroho's versioned *Time-Series Forecasting* notebook is the direct reference for the same dataset and craving outcome. Its original fitted models use target-day predictors, so report the original scores in their own evaluation context. The proposed next-day adaptation provides the matched benchmark. Kate's second review, *Smoking Addiction Insights*, concerns a different regression target and informs the background. [Source and version evidence](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) · [Milestone 2, p. 9](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=9)

## Implementation and evidence

The prediction task is agreed. The feature definitions, tuning plan, and reference adaptation are proposed for team review. The shared forecasting implementation and model results are pending. Record consequential protocol choices in the [decision log](decisions.md), link each actual run through the [experiment template](experiment_template.md), and report performance within the synthetic cohort and observed days. Use the [dataset audit](../data/README.md) as preparation evidence and the [rubric](Rubric.md) to check the final report.
