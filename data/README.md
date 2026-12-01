# Dataset access and verified file

The selected source is **[Smoking Addiction Dataset, Kaggle version 1](https://www.kaggle.com/datasets/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset/versions/1)**. The bundled [Kaggle metadata snapshot](provenance_AI_assisted/evidence/kaggle_metadata_20261116.json), saved during the provenance work recorded on 2026-11-16, identifies dataset `11749711`, version 1 and reports a CC0: Public Domain license. Its source is the [official metadata endpoint](https://www.kaggle.com/api/v1/datasets/view/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset). The [source record and verification code](provenance_AI_assisted/README.md) reproduce the file, metadata, source-comparison, and Git-storage checks. CC0 is attributed to publisher metadata; it is not inferred from the CSV.

Keep the unchanged file at `data/raw/Nicotine_Craving_Anxiety_Dynamics_30Days.csv`. The verified file has **30,000 records, 35 columns, 1,000 participants, and days 1–30 per participant**, with no duplicate participant-day keys. There are **349 missing Overall_Craving_Score values**. The tracked [dataset description](../work/andres/02_dataset_description/dataset_description.md) and [AI-assisted schema and quality audit](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) document these measurements; the [full audit results](../work/andres/02_dataset_description/dataset_audit_AI_assisted/results/audit_results.json) identify the same input hash.

File size: **4,286,125 bytes**. SHA-256:

```text
7218b9c5925d3c4b69ef7dc0153861778f8a9e4deb67dfa5a7242c7a0d13b907
```

The raw CSV matches the Kaggle version-1 CSV and the NumiKun copy at commit `aa3faf512362f941721a85793e65baf5c3c7d760`. Its Git blob identifier is `80bbba4a3289940698a2926618bf0f5f1525e69f`. The verifier's `--online` mode retrieves both sources and compares their bytes with the tracked file. Offline mode checks the local CSV and bundled metadata. The [Git attributes](../.gitattributes) preserve the exact source bytes on checkout, including on Windows.

## Reproduce the verification

From the repository root, run the local checks with Python's standard library:

```powershell
python data/provenance_AI_assisted/verify.py
```

To retrieve the public sources again and compare them directly:

```powershell
python data/provenance_AI_assisted/verify.py --online --output tmp/provenance_check.json
```

Choose a new output filename for each saved run; existing reports are never overwritten. Downloads are compared in memory and the raw CSV is never replaced. The JSON report distinguishes passed, failed, unavailable, and unperformed checks. See the [verification guide](provenance_AI_assisted/README.md) for saved-file comparisons, exit codes, and tests.

For the complete descriptive measurements and their explanations, follow the [statistical audit reproduction instructions](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md).

## Protocol and storage

The [group learning objective](../docs/learning_objective.md) specifies the prediction horizon, information cutoff, and evaluation population. The [methodology](../docs/methodology.md) links the proposed eligibility criteria and preprocessing rules for the forecasting experiment.

Use the tracked CSV as the single raw copy for all analyses. The [.gitignore](../.gitignore) excludes newly added files under `data/raw/` and `data/processed/`, apart from the directory markers. The provenance verifier checks that the canonical CSV remains tracked and that derived data stays outside the Git index.
