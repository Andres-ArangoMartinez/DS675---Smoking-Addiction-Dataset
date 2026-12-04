# DS675 Milestone 4 · Forecasting next-day nicotine craving

Kate Sazonova, Nahreg Rastguelenian, and Andres Arango Martinez.

We forecast the next day's `Overall_Craving_Score` for previously observed simulated nicotine-pouch users. The experiment measures whether psychological measurements or daily habits improve on a profile-and-history forecast when every input is available by the end of the preceding day. The task extends the predictor-group question proposed in Milestone 2 with a forecast cutoff and a chronological test. [Learning objective](docs/learning_objective.md) · [Milestone 2 proposal, pp. 13–14](Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## Held-out findings

Eight methods issued forecasts on days 26–30 and scored the same 4,930 observed participant-days. The reference Ridge scored **0.531967 MAE**, the cutoff-aligned Kaggle Ridge **0.524710**, and the participant's historical median **0.508347**. All three 95% paired bootstrap intervals for added predictor groups included zero. The AI-assisted exploratory sweep and individual Ridge pilot used development data through day 25. [Frozen evaluation](work/andres/06_experiments/runs/final_20261203/README.md) · [Development studies](work/andres/06_experiments/README.md)

## Evidence and reproduction

| What to find | Location |
| --- | --- |
| Report, build commands, and section-level evidence | [Read the report (PDF)](report/main.pdf) · [Build guide](report/README.md) |
| Rubric and evidence for the reported claims | [Milestone 4 rubric](docs/Rubric.md) · [Evidence review](docs/evidence_review.md) |
| Source data, descriptive audit, and provenance | [Data guide](data/README.md) · [Dataset description](work/andres/02_dataset_description/dataset_description.md) · [Executable audit](work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) |
| Predictor definitions, fitting, and evaluation | [Approved methodology](docs/methodology.md) · [Prepared development tables](data/processed/next_day/development/) · [Preparation guide](work/andres/05_data_preparation/README.md) |
| Related work and versioned Kaggle benchmark | [Related-work review](work/andres/01_related_work_sources/Background.md) · [Kaggle comparison](docs/methodology.md#comparison-with-kaggle-work) |
| Modeling code, figures, and tables | [Executable entry points](src/README.md) · [Recorded outputs](results/README.md) · [Notebook index](notebooks/README.md) |
| Group documentation | [Contribution record](docs/contributions.md) · [Work plan and execution record](docs/work_plan.md) · [Presentation guide](presentation/README.md) |

The course submission consists of one **5–8-page report** and one **5–10-minute group video**. The submitted report must link the original proposal, code, and group video. The Week 14 discussion post includes both deliverables. [Submission requirements](docs/Rubric.md#submitting-your-work)
