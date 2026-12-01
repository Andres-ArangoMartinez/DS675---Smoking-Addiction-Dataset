# Work plan

## Current status and next actions

Owners and reviewers for the open tasks are for the group to assign.

| Item | Status | Evidence or next action |
| --- | --- | --- |
| Define the prediction task | Agreed | [Learning objective](learning_objective.md) fixes the target, population, horizon, cutoff, and feature-group comparison. |
| Verify the dataset and direct Kaggle reference | Documented | [Data version and audit](../data/README.md) · [Kaggle source review](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) |
| Review the experiment design | Proposed | Review the specified cohorts, predictor groups, model selection, and adapted Kaggle reference in the [methodology](methodology.md). Record agreed details in [decisions.md](decisions.md). |
| Implement the shared forecasting workflow | Pending | Build and check cutoff-safe features, chronological splits, preprocessing, and the training-mean and persistence baselines. Use the [shared code guide](../src/README.md) and [experiment record](experiment_template.md). |
| Run and reproduce the comparisons | Pending | Use the reviewed protocol to tune models, compare feature variants and the adapted Kaggle reference, then reproduce the reported metrics from the same scoring rows. Record outputs under [results/](../results/README.md). |
| Complete the report and video | In preparation | Integrate verified findings and contributions into the [LaTeX draft](../report/README.md). Review the report and make the [group video](../presentation/README.md) once the results are available. |

The report must link to Milestone 2, code, and the final video. Record completed member work in [contributions.md](contributions.md) and use the [rubric](Rubric.md) to review the submission.

## Rubric to evidence

| Criterion | Evidence the completed project must provide | Main locations |
| --- | --- | --- |
| Objectives (3) | Precise supervised task, dataset characteristics, and suitability | [Learning objective](learning_objective.md) · [Data guide](../data/README.md) |
| Methodology (5) | Justified preparation, models, training and testing, validation and tuning, and a fair Kaggle comparison | [Methodology](methodology.md) · [Experiment records](../results/README.md) |
| Contributions and Originality (4) | Documented extension beyond prior work, full attribution, and each member's involvement in coding, writing, and presentation | [Related work](../work/andres/01_related_work_sources/README.md) · [Contribution record](contributions.md) · [Report](../report/README.md) |
| Presentation (3) | Clear 5–8 page report with names, contributions, and required links, plus a 5–10 minute video with all members | [Report guide](../report/README.md) · [Presentation guide](../presentation/README.md) |
