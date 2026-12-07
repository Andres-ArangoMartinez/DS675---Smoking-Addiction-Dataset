# DS675 Milestone 4 · Forecasting next-day nicotine craving

Kate Sazonova, Nahreg Rastguelenian, and Andres Arango Martinez.

**[Final report (PDF)](report/main.pdf)** · **[PowerPoint](presentation/DS675-Milestone4.pptx)**

We forecast the next day's `Overall_Craving_Score` for previously observed simulated nicotine-pouch users. The experiment measures whether psychological measurements or daily habits improve on a profile-and-history forecast when every input is available by the end of the preceding day. The task extends the predictor-group question proposed in Milestone 2 with a forecast cutoff and a chronological test. [Learning objective](docs/learning_objective.md) · [Milestone 2 proposal, pp. 13–14](Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## Held-out findings

Andres and Kate evaluated eight methods on the same 4,930 observed participant-days from days 26–30.

| Test MAE | Andres | Kate |
| --- | ---: | ---: |
| Reference Ridge | 0.531967 | 0.531907 |
| Adapted Kaggle Ridge | 0.524710 | 0.524142 |
| Participant historical median | **0.508347** | **0.508347** |

Adding psychology, habits, or both changed MAE by less than 0.0004 craving-score points in either implementation. All six pointwise 95% paired participant-bootstrap intervals included zero. The adapted Kaggle Ridge gave the lowest error among fitted models. The historical median gave the lowest error overall. The AI-assisted sweep and participant-specific Ridge pilot used development data through day 25.

## Team experiments

| Member | Scope | Evidence and reproduction |
| --- | --- | --- |
| Andres Arango Martinez | Chronological development and frozen test | [Experiment index](work/andres/06_experiments/README.md) · [Frozen evaluation](work/andres/06_experiments/runs/final_20261203/README.md) · [Original forecasts](work/andres/06_experiments/runs/final_20261203/forecasts.csv) |
| Kate Sazonova | Chronological development and held-out evaluation | [Training](work/kate/training/README.md) · [Evaluation](work/kate/evaluation/README.md) · [Experiment summary](work/kate/reporting/results.md) |
| Nahreg Rastguelenian | Independent development comparison on 4,932 observed outcomes from days 21–25 | [Experiment guide](work/nahreg/experiments/README.md) · [Notebook](work/nahreg/experiments/experiment_notebook.ipynb) · [Paired comparisons](work/nahreg/experiments/holdout_comparisons.csv) |

## Evidence and reproduction

| What to find | Location |
| --- | --- |
| Report, build commands, and section-level evidence | [Build guide and section evidence](report/README.md) |
| Rubric and evidence for the reported claims | [Milestone 4 rubric](docs/Rubric.md) · [Evidence review](docs/evidence_review.md) |
| Source data, descriptive audit, and provenance | [Data guide](data/README.md) · [Dataset description](work/andres/02_dataset_description/dataset_description.md) · [Executable audit](work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) |
| Predictor definitions, fitting, and evaluation | [Approved methodology](docs/methodology.md) · [Prepared development tables](data/processed/next_day/development/) · [Preparation guide](work/andres/05_data_preparation/README.md) |
| Related work and versioned Kaggle benchmark | [Related-work review](work/andres/01_related_work_sources/Background.md) · [Kaggle comparison](docs/methodology.md#comparison-with-kaggle-work) |
| Modeling code, figures, and tables | [Executable entry points](src/README.md) · [Recorded outputs](results/README.md) · [Notebook index](notebooks/README.md) |
| AI assistance | [Evidence archive](work/andres/evidence%20_%20AI_assistance/README.md) · [Student intervention record](work/andres/evidence%20_%20AI_assistance/student_intervention.md) |
| Group documentation | [Contribution record](docs/contributions.md) · [Execution record](docs/work_plan.md) · [Decision log](docs/decisions.md) · [Presentation guide](presentation/README.md) |
