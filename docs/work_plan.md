# Work plan

## Current status and next actions

The team is executing the [approved methodology](methodology.md#approved-experimental-protocol). Start from the [shared development tables](../data/processed/next_day/development/) and record the [manifest](../data/processed/next_day/development/manifest.json) used by each run.

| Item | Status | Evidence or next action |
| --- | --- | --- |
| Define the prediction task | Agreed | [Learning objective](learning_objective.md) fixes the target, population, horizon, cutoff, and feature-group comparison. |
| Verify the dataset and direct Kaggle reference | Documented | [Data version and audit](../data/README.md) · [Kaggle source review](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) |
| Adopt the methodology | Approved | The [detailed methodology](../work/andres/04_methodology/propose_methodology.md) defines the cohorts, predictors, model selection, matched Kaggle benchmark, and final evaluation. [Decision log](decisions.md) |
| Prepare the shared development data | Verified | The seven verified files cover target days 2–25. Use the [preparation guide](../work/andres/05_data_preparation/README.md) to verify the files and the [notebook](../work/andres/05_data_preparation/prepare_development.ipynb) for fitting-only preprocessing. |
| Run trial fits | Current modeling step | Fit one candidate per family on the reference predictors in fold 1. Check 8,901 fitting rows, 3,000 finite forecasts, and 2,964 scoring keys. Recalculate MAE from the keyed predictions. [Training checks](../work/andres/04_methodology/propose_methodology.md#training-checks) |
| Tune and select a family | Pending results | Tune the reference model for each family over the three expanding-window folds in days 2–20. Rank by pooled MAE on 9,888 scoring keys. Refit each family's selected candidate on days 2–20 and choose the family by reference MAE on days 21–25. [Selection protocol](../work/andres/04_methodology/propose_methodology.md#models-and-hyperparameter-selection) |
| Compare the four feature variants on validation | Pending results | Use the selected family's settings for all variants. Fit on days 2–20 and score the same observed outcomes on days 21–25. Compute the training-mean baseline from days 2–20. [Feature comparisons](../work/andres/04_methodology/propose_methodology.md#3-model-selection-and-feature-comparisons) · [Baselines](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) |
| Run and reproduce the final evaluation | Pending results | Freeze the feature lists, settings, and scoring rules. Refit the four variants and adapted Ridge on days 2–25, then generate the separate days 26–30 export. Save 5,000 keyed forecasts per method before joining outcomes. Score the same 4,930 outcomes for the five fitted models and three baselines. Report MAE, RMSE, R², and paired participant bootstrap intervals for changes in MAE. [Matched benchmark](../work/andres/04_methodology/propose_methodology.md#4-kaggle-comparison-under-the-same-forecast-protocol) · [Final evaluation](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) |
| Complete the report and video | In preparation | Integrate verified findings and contributions into the [LaTeX draft](../report/README.md). Review the report and make the [group video](../presentation/README.md) once the results are available. |

Record each run using the [experiment template](experiment_template.md) and store reviewed outputs under [results/](../results/README.md). The report must link to Milestone 2, code, and the final video. Record completed member work in [contributions.md](contributions.md) and use the [rubric](Rubric.md) to review the submission.

## Rubric to evidence

| Criterion | Evidence the completed project must provide | Main locations |
| --- | --- | --- |
| Objectives (3) | Precise supervised task, dataset characteristics, and suitability | [Learning objective](learning_objective.md) · [Data guide](../data/README.md) |
| Methodology (5) | Justified preparation, models, training and testing, validation and tuning, and a fair Kaggle comparison | [Methodology](methodology.md) · [Experiment records](../results/README.md) |
| Contributions and Originality (4) | Documented extension beyond prior work, full attribution, and each member's involvement in coding, writing, and presentation | [Related work](../work/andres/01_related_work_sources/README.md) · [Contribution record](contributions.md) · [Report](../report/README.md) |
| Presentation (3) | Clear 5–8 page report with names, contributions, and required links, plus a 5–10 minute video with all members | [Report guide](../report/README.md) · [Presentation guide](../presentation/README.md) |
