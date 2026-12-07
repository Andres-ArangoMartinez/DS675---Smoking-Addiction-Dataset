# Dataset access and verified file

The selected source is **[Smoking Addiction Dataset, Kaggle version 1](https://www.kaggle.com/datasets/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset/versions/1)**. The bundled [Kaggle metadata snapshot](provenance_AI_assisted/evidence/kaggle_metadata_20261116.json), saved during the provenance work recorded on 2026-11-16, identifies dataset `11749711`, version 1 and reports a CC0: Public Domain license. Its source is the [official metadata endpoint](https://www.kaggle.com/api/v1/datasets/view/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset). The [source record and verification code](provenance_AI_assisted/README.md) reproduce the file, metadata, source-comparison, and Git-storage checks. CC0 is attributed to publisher metadata; it is not inferred from the CSV.

Use the [tracked raw CSV](raw/Nicotine_Craving_Anxiety_Dynamics_30Days.csv) at `data/raw/Nicotine_Craving_Anxiety_Dynamics_30Days.csv`. The verified file has **30,000 records, 35 columns, 1,000 participants, and days 1–30 per participant**, with no duplicate participant-day keys. There are **349 missing Overall_Craving_Score values**. The tracked [dataset description](../work/andres/02_dataset_description/dataset_description.md) and [AI-assisted schema and quality audit](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) document these measurements; the [full audit results](../work/andres/02_dataset_description/dataset_audit_AI_assisted/results/audit_results.json) identify the same input hash.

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

## Shared development data

Use [`data/processed/next_day/development/`](processed/next_day/development/) as the common source for team experiments. Its seven files contain the keyed predictors, observed outcomes, fold memberships, historical baselines, adapted Kaggle predictors, training-quality summaries, and the [manifest](processed/next_day/development/manifest.json). Record the manifest revision or SHA-256 in each run. The [preparation guide](../work/andres/05_data_preparation/README.md) shows how to verify the tables against the approved protocol and regenerate them from the raw CSV.

The [.gitignore](../.gitignore) allows exactly the seven shared development files alongside the directory markers. The legacy `data/processed/next_day_protocol_v1.csv`, ad hoc copies, and the separate test export stay local. The [Git attributes](../.gitattributes) preserve the shared files' bytes so the manifest hashes work across checkouts.

The [approved methodology](../docs/methodology.md) uses days 2–20 for training and tuning and days 21–25 for model-family validation. The [archived final run](../work/andres/06_experiments/runs/final_20261203/README.md) covers days 26–30 and links the exact reproduction commands. Current analyses can read the tracked seven-file development export. To regenerate the archived exports and their fingerprints, use the [pinned checkout](../docs/evidence_review.md#repeat-the-checks).
