# Milestone 4 work plan and execution record

The [approved methodology](methodology.md) defines the split, selection rule, feature groups, Kaggle adaptation, and test metrics. This record links each executed stage to evidence. The [original work plan](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/e760fc41cc5af59039f5cbead0b845b01cb41a43/docs/work_plan.md) captures the design before execution.

## Evidence by stage

| Stage | Implementation and verification |
| --- | --- |
| Learning task and source | Next-day regression for previously observed simulated participants. The project pins Kaggle v1 and checks the raw file and panel keys. [Objective](learning_objective.md) · [Data provenance](../data/README.md) |
| Prepared development data | The generator and independent verifier check cohort counts, types, history cutoffs, and fold memberships. [Manifest](../data/processed/next_day/development/manifest.json) · [Verification guide](../work/andres/05_data_preparation/README.md) |
| Fold-1 implementation trial | One reference configuration per model family was evaluated on 2,964 observed validation outcomes from 3,000 issued forecasts. [Trial record](../work/andres/06_experiments/runs/fold1_trial_20261203/run.json) · [Metrics](../work/andres/06_experiments/runs/fold1_trial_20261203/metrics.csv) |
| Inner tuning and family selection | The approved search fitted 29 configurations across three inner folds. It selected Ridge with `alpha=1` based on reference MAE on days 21–25. [Tuning verification](../work/andres/06_experiments/runs/inner_tuning_20261203/verification.json) · [Family scores](../work/andres/06_experiments/runs/development_v1/family_validation.csv) |
| Development feature comparison | Four predictor sets shared the selected settings and the same 4,932 scored outcomes. [Verified validation comparison](../work/andres/06_experiments/runs/feature_comparison_20261203/review.md) |
| Frozen test design | The run recorded data and code fingerprints, predictor lists, transforms, and the scoring procedure before preparing the test set. [Frozen configuration](../work/andres/06_experiments/runs/final_20261203/frozen_config.json) |
| Held-out test and independent verification | Five fitted models and three baselines generated 5,000 forecasts each before joining outcomes. Metrics, paired reductions, and intervals were verified on the common 4,930 outcomes. [Final run and reproduction](../work/andres/06_experiments/runs/final_20261203/README.md) · [Verification](../work/andres/06_experiments/runs/final_20261203/verification.json) |
| Complementary development analyses | The AI-assisted sweep and participant-specific Ridge pilot are discussed using results from days 21–25. [Sweep](../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md) · [Pilot](../work/andres/06_experiments/runs/participant_ridge_20261203/review.md) |
| Report and figures | The report links claims to run records, and the asset generator rebuilds the figures and tables. [Report guide](../report/README.md) · [Report assets](../results/README.md#report-assets) |

## Review and submission criteria

The [evidence review](evidence_review.md) maps the report to the rubric and identifies the source of each kind of claim. The [contribution record](contributions.md) documents attributed work. The course submission format and public video requirements are in [the rubric](Rubric.md#submitting-your-work) and the [presentation guide](../presentation/README.md).
