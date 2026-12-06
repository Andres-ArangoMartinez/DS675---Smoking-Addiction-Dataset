# Notebooks and experiment code

- [Nahreg’s executed experiment](../work/nahreg/experiments/experiment_notebook.ipynb) compares three model families and evaluates the selected pipelines on days 21–25. [Results and reproduction guide](../work/nahreg/experiments/README.md)

- Kate's [development notebook](../work/kate/training/nicotine_forecasting.ipynb) and [final evaluation notebook](../work/kate/evaluation/nicotine_final_evaluation.ipynb) document the reference-based tuning and held-out comparison. [Evaluation guide](../work/kate/evaluation/README.md)
- The [development preparation notebook](../work/andres/05_data_preparation/prepare_development.ipynb) regenerates and verifies the keyed tables and demonstrates fitting preprocessing inside the inner folds. [Execution guide](../work/andres/05_data_preparation/README.md#use-the-tables-for-training)
- The [AI-assisted dataset audit notebook](../work/andres/02_dataset_description/dataset_audit_AI_assisted/dataset_audit_AI_assisted.ipynb) supports the descriptive analysis. Its [reproduction guide](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) identifies the source snapshot, calculations, and outputs.

Model training, scoring, and figure generation use the versioned command-line runners and independent verifiers in the [code guide](../src/README.md).
