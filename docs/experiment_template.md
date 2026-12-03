# Individual experiment record

Copy this template to `results/experiments/<experiment-id>/record.md`. Replace the fields with evidence from the recorded run and link the exact revisions used.

- **ID, author, date, and question**
- **Versions used** — Record the code commit and any local changes, the protocol or configuration revision, the source CSV version and SHA-256, the [shared development manifest](../data/processed/next_day/development/manifest.json) revision or SHA-256, and the Python and dependency versions. Record the separate test manifest for final runs.
- **Experiment settings** — List feature groups, model settings, split and fold boundaries, preparation, tuning budget, seeds, and metrics. Link the versioned definitions and document any overrides.
- **Execution** — Give the commands or notebook path and execution order needed to reproduce the run.
- **Results and outputs** — Link measured metrics, split counts, scoring keys or their fingerprint, and saved predictions or their reproducible location. Identify the partition, units, and aggregation.
- **Interpretation** — Explain the comparison with baselines or the adapted Kaggle reference, limitations, deviations, and external method or code attribution.

Use the [methodology](methodology.md), [data guide](../data/README.md), and [shared code guide](../src/README.md) for conventions. When copying this record, replace those references with links to the exact protocol, data record, and environment used for the run.
