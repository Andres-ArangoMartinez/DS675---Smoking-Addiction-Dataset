# DS675 Milestone 4: Smoking Addiction Dataset

**Group members:** Kate Sazonova, Nahreg Rastguelenian, and Andres Arango Martinez.

**Research question.** How does next-day prediction error change when today's psychological measurements, daily habits, or both are added to a model that uses the participant's profile and recent craving and nicotine-use history? The group will predict `Overall_Craving_Score` for previously observed simulated participants, building on Kate's feature-group comparison in Milestone 2. [Learning objective](docs/learning_objective.md) · [Milestone 2 proposal, pp. 13–14](Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

**Current stage.** The approved methodology and verified development data are available. Andres has completed the fold 1 trial, inner-fold tuning for the three model families, and the four predictor comparisons on days 21–25. These individual results are available for team review. [Approved methodology](docs/methodology.md#approved-experimental-protocol) · [Shared development tables](data/processed/next_day/development/) · [Development evidence](docs/methodology.md#implementation-and-evidence)

**Development findings.** In Andres's run, Ridge had the lowest MAE among the three fitted reference models. Adding psychology or habits changed MAE very little. The participant's historical median had the lowest error among the methods compared. The next group steps are to review the development evidence, record the frozen settings, and evaluate days 26–30. The report and group video will include the reviewed results and member contributions. [Predictor comparison](work/andres/06_experiments/runs/feature_comparison_20261203/review.md) · [Work plan](docs/work_plan.md)

## Project materials

| What to find | Location |
| --- | --- |
| Course requirements and grading criteria | [Milestone 4 rubric](docs/Rubric.md) |
| Dataset access, hashes, and verification | [Data guide](data/README.md) · [Kaggle version 1](https://www.kaggle.com/datasets/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset/versions/1) |
| Dataset description and reproducible audit | [Dataset description](work/andres/02_dataset_description/dataset_description.md) · [Audit instructions](work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) |
| Prior work and the Kaggle comparison | [Related-work review](work/andres/01_related_work_sources/Background.md) · [Source library](work/andres/01_related_work_sources/README.md) |
| Agreed objective and approved protocol | [Learning objective](docs/learning_objective.md) · [Methodology](docs/methodology.md) |
| Shared development data | [Prepared tables](data/processed/next_day/development/) · [Manifest](data/processed/next_day/development/manifest.json) · [Reproduction guide](work/andres/05_data_preparation/README.md) · [Preparation notebook](work/andres/05_data_preparation/prepare_development.ipynb) |
| Individual development experiments | [Approved-model results](work/andres/06_experiments/findings.md) · [Individual Ridge pilot](work/andres/06_experiments/runs/participant_ridge_20261203/review.md) · [Exploratory sweep results](work/andres/06_experiments/runs/exploratory_sweep_20261203/validation.csv) |
| Shared workflow and experiment records | [Code](src/README.md) · [Notebooks](notebooks/README.md) · [Results](results/README.md) |
| Group work and contributions | [Collaboration](CONTRIBUTING.md) · [Work plan](docs/work_plan.md) · [Decision log](docs/decisions.md) · [Contribution record](docs/contributions.md) |
| Report and presentation | [LaTeX draft and build guide](report/README.md) · [Presentation guide](presentation/README.md) |

The group will submit a single **5–8 page report** and a single **5–10 minute video**. The final report will link to the Milestone 2 proposal, project code, and group video. [Submission requirements](docs/Rubric.md#submitting-your-work)
