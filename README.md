# DS675 Milestone 4: Smoking Addiction Dataset

**Group members:** Kate Sazonova, Nahreg Rastguelenian, and Andres Arango Martinez.

**Research question.** How does next-day prediction error change when today's psychological measurements, daily habits, or both are added to a model that uses the participant's profile and recent craving and nicotine-use history? At the close of day *t*, the group predicts day *t + 1* `Overall_Craving_Score` for previously observed simulated participants. The task builds on Kate's feature-group comparison in Milestone 2. [Learning objective](docs/learning_objective.md) · [Milestone 2 proposal, pp. 13–14](Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

**Shared protocol.** Use the verified development tables and record the same data manifest for each run. Fit and tune on target days 2–20, compare model families and predictor groups on days 21–25, and reserve days 26–30 for final evaluation. The final comparison includes an adaptation of the versioned Kaggle Ridge notebook using the same forecast cutoff and scoring rows as the team models. [Approved methodology](docs/methodology.md#approved-experimental-protocol) · [Data manifest](data/processed/next_day/development/manifest.json) · [Kaggle comparison](docs/methodology.md#comparison-with-kaggle-work)

**Current stage.** Andres's trial fits, tuning runs, and four predictor-group comparisons are available for team review. On validation days 21–25, Ridge had the lowest MAE among the three fitted reference models. Adding psychology, habits, or both made little difference to MAE. The participant's historical median had the lowest MAE among the methods scored in that run. [Development findings](work/andres/06_experiments/findings.md)

**Next group step.** Review the development evidence and record the final configuration before preparing the test export. The evaluation on days 26–30 is pending. The work plan lists the evidence needed for each stage and the rubric criteria. [Current work plan](docs/work_plan.md#current-status-and-next-actions) · [Final evaluation](docs/methodology.md#final-evaluation-and-reporting)

## Project materials

| What to find | Location |
| --- | --- |
| Course requirements and grading criteria | [Milestone 4 rubric](docs/Rubric.md) |
| Dataset access, hashes, and verification | [Data guide](data/README.md) · [Kaggle version 1](https://www.kaggle.com/datasets/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset/versions/1) |
| Dataset description and reproducible audit | [Dataset description](work/andres/02_dataset_description/dataset_description.md) · [Audit instructions](work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) |
| Prior work and the Kaggle comparison | [Related-work review](work/andres/01_related_work_sources/Background.md) · [Source library](work/andres/01_related_work_sources/README.md) |
| Agreed objective and approved protocol | [Learning objective](docs/learning_objective.md) · [Methodology](docs/methodology.md) |
| Shared development data | [Prepared tables](data/processed/next_day/development/) · [Manifest](data/processed/next_day/development/manifest.json) · [Reproduction guide](work/andres/05_data_preparation/README.md) · [Preparation notebook](work/andres/05_data_preparation/prepare_development.ipynb) |
| Individual runs under the approved methodology | [Development findings](work/andres/06_experiments/findings.md) |
| Separate exploratory studies | [Individual Ridge pilot](work/andres/06_experiments/runs/participant_ridge_20261203/review.md) · [Model and feature sweep](work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md) |
| Shared workflow and experiment records | [Code](src/README.md) · [Notebooks](notebooks/README.md) · [Results](results/README.md) |
| Group work and contributions | [Collaboration](CONTRIBUTING.md) · [Work plan](docs/work_plan.md) · [Decision log](docs/decisions.md) · [Contribution record](docs/contributions.md) |
| Report and presentation | [LaTeX draft and build guide](report/README.md) · [Presentation guide](presentation/README.md) |

The group will submit a single **5–8 page report** and a single **5–10 minute video**. The report will name each member's contributions and link to the Milestone 2 proposal, project code, and group video. The team will also post the report and video with a brief description in the Week 14 discussion. [Submission requirements](docs/Rubric.md#submitting-your-work)
