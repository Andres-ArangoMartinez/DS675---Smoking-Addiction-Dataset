# Work plan

## Current status and next actions

Andres's runs cover the approved development stages. The next group milestone is to review the members' evidence and record the configuration for final evaluation. Start from the shared development tables and record the manifest used by each run. [Approved methodology](methodology.md#approved-experimental-protocol) · [Shared development tables](../data/processed/next_day/development/) · [Input manifest](../data/processed/next_day/development/manifest.json)

| Item | Status | Evidence or next action |
| --- | --- | --- |
| Define the prediction task | Agreed | [Learning objective](learning_objective.md) fixes the target, population, horizon, cutoff, and feature-group comparison. |
| Verify the dataset and direct Kaggle reference | Documented | [Data version and audit](../data/README.md) · [Kaggle source review](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) |
| Adopt the methodology | Approved | The [detailed methodology](../work/andres/04_methodology/propose_methodology.md) defines the cohorts, predictors, model selection, matched Kaggle benchmark, and final evaluation. [Decision log](decisions.md) |
| Prepare the shared development data | Verified | The seven verified files cover target days 2–25. Use the [preparation guide](../work/andres/05_data_preparation/README.md) to verify the files and the [notebook](../work/andres/05_data_preparation/prepare_development.ipynb) for fitting-only preprocessing. |
| Run trial fits | Andres's run verified | The trial used 8,901 fitting rows and generated 3,000 finite forecasts per model. MAE was calculated from 2,964 scored keys. [Published trial metrics](../work/andres/06_experiments/runs/fold1_trial_20261203/metrics.csv) |
| Tune and select a family | Andres's run verified | Twenty-nine candidates were ranked over 9,888 scored inner-fold keys each. Ridge with `alpha=1` achieved the lowest reference MAE among the three families on days 21–25 in this run. [Inner tuning verification](../work/andres/06_experiments/runs/inner_tuning_20261203/verification.json) · [Family validation](../work/andres/06_experiments/runs/development_v1/family_validation.csv) |
| Compare the four feature variants on validation | Andres's run verified | The four variants and three baselines were compared on the same 4,932 observed outcomes. [Feature comparison and evidence](../work/andres/06_experiments/runs/feature_comparison_20261203/review.md) |
| Review additional experiments | Exploratory evidence available | The individual Ridge pilot and the broader model sweep inform the discussion. Keep the approved feature comparisons as the primary analysis. [Individual pilot](../work/andres/06_experiments/runs/participant_ridge_20261203/review.md) · [Sweep validation](../work/andres/06_experiments/runs/exploratory_sweep_20261203/validation.csv) |
| Review team evidence and freeze settings | Next group step | Each member records their own work and conclusions in `work/`. Use the same manifest and compare scoring keys before consolidating results. Record the agreed feature lists, model settings, and scoring rules before opening the final test period. [Decision log](decisions.md) · [Contribution record](contributions.md) |
| Run and reproduce the final evaluation | Pending results | With the recorded settings, refit the four variants and adapted Ridge on days 2–25, then generate the separate days 26–30 export. Save 5,000 keyed forecasts per method before joining outcomes. Score the same 4,930 outcomes for the five fitted models and three baselines. Report MAE, RMSE, R², and paired participant bootstrap intervals for changes in MAE. [Matched benchmark](../work/andres/04_methodology/propose_methodology.md#4-kaggle-comparison-under-the-same-forecast-protocol) · [Final evaluation](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) |
| Complete the report and video | In preparation | Integrate verified findings and contributions into the [LaTeX draft](../report/README.md). Review the report, make the [group video](../presentation/README.md), and submit both with a brief description to the Week 14 Discussion Forum. [Submission requirements](Rubric.md#submitting-your-work) |

Use the [experiment template](experiment_template.md) for each run. Keep individual work in `work/` and integrate reviewed group outputs into [results/](../results/README.md). For a clean-checkout reproduction, regenerate the local forecast files and verify the sweep outputs in a consistent UTF-8/LF form because the current sweep verifier compares byte hashes. The report must link to Milestone 2, code, and the final video. Record completed member work in [contributions.md](contributions.md) and use the [rubric](Rubric.md) to review the submission.

## Rubric to evidence

| Criterion | Evidence the completed project must provide | Main locations |
| --- | --- | --- |
| Objectives (3) | Precise supervised task, dataset characteristics, and suitability | [Learning objective](learning_objective.md) · [Data guide](../data/README.md) |
| Methodology (5) | Justified preparation, models, training and testing, validation and tuning, and a fair Kaggle comparison | [Methodology](methodology.md) · [Experiment records](../results/README.md) |
| Contributions and Originality (4) | Documented extension beyond prior work, full attribution, and each member's involvement in coding, writing, and presentation | [Related work](../work/andres/01_related_work_sources/README.md) · [Contribution record](contributions.md) · [Report](../report/README.md) |
| Presentation (3) | Clear 5–8 page report with names, contributions, and required links, plus a 5–10 minute video with all members | [Report guide](../report/README.md) · [Presentation guide](../presentation/README.md) |
