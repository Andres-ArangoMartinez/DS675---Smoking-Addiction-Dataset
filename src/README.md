# Forecasting and report code

This directory contains the portable runner for Kate's scripts, the report asset generator, its dependencies, and its regression tests. Other runners live with their experiment records. Run Kate's portable scripts and the report asset commands from the current repository root. Use the [pinned checkout](../docs/evidence_review.md#repeat-the-checks) for exact reproduction of Andres's archived preparation, development, and frozen-test runs.

| Task | Executable entry points and setup |
| --- | --- |
| Verify dataset provenance and descriptive claims | [Provenance verifier](../data/provenance_AI_assisted/README.md) and [statistical audit code and notebook](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) |
| Generate and verify the chronological tables | [Preparation code and commands](../work/andres/05_data_preparation/README.md) |
| Reproduce model selection and feature-group validation | [Development runner and independent scorer](../work/andres/06_experiments/README.md#reproduce-from-the-repository-root) |
| Reproduce the frozen test | [Final runner, scorer, and environment](../work/andres/06_experiments/runs/final_20261203/README.md#reproduce-locally) |
| Rebuild the complementary development analyses | [AI-assisted exploratory sweep](../work/andres/06_experiments/README.md#ai-assisted-exploratory-model-and-feature-sweep) and [individual Ridge pilot](../work/andres/06_experiments/README.md#shared-versus-individual-ridge-models) |
| Reproduce Kate's development and final evaluation | [Training guide](../work/kate/training/README.md) and [portable script runner](reproduce_kate.py) |
| Regenerate the report figures and tables | [Asset generator](build_milestone4_assets.py), [regression tests](test_milestone4_assets.py), [pinned report dependencies](requirements-report.txt), and [commands](../report/README.md#regenerate-the-figures-and-tables) |

The [first-fold record](../work/andres/06_experiments/runs/fold1_trial_20261203/run.json) documents the implementation trial. The full development runner's [candidate-fold table](../work/andres/06_experiments/runs/development_v1/candidate_folds.csv) reproduces those three first candidates as part of the approved search.
