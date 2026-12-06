# DS675 AI-assistance evidence

This archive indexes Andres's AI-assisted conversations by project activity. The [contribution record](../../../docs/contributions.md#ai-assistance-and-sources) documents attribution, and the [project evidence review](../../../docs/evidence_review.md) links to the scientific records.

## Evidence index

A **complete transcript** covers the original conversation in order, with its user prompts, assistant replies, and relevant attachments. A **partial transcript** has a known gap. An **unverified transcript** is a saved local copy that still needs comparison with the source session. A **shared conversation link** points to a hosted snapshot. The original URL is preserved in a text file. Prompts and other attachments are supporting records. There are currently **zero verified complete transcripts** in this archive.

| Activity | Archived records | Still needed |
| --- | --- | --- |
| Repository setup and review | [Unverified transcript](repository_setup/transcript_unverified.md), [shared link](repository_setup/shared_conversation.txt), [initial setup prompt](repository_setup/initial_setup_prompt.txt), and [repository review prompt](repository_setup/repository_review_prompt.txt). These cover the project scaffold and team workflow. | Compare the local transcript and both prompts with the original session. Add the complete export if the saved record has gaps. |
| Prior-work and dataset review | [Partial transcript](prior_work_review/partial_transcript.md), [shared link](prior_work_review/shared_conversation.txt), [literature review prompt](prior_work_review/literature_review_prompt.txt), and [empty follow-up attachment](prior_work_review/empty_followup_attachment.txt). The transcript references that attachment in its second user turn. [Related-work record](../01_related_work_sources/README.md) | Export the complete conversation and recover the missing attachment content from the original session if available. |
| Dataset audit | [Shared link](dataset_audit/shared_conversation.txt). The [dataset description](../02_dataset_description/dataset_description.md) and [audit reproduction guide](../02_dataset_description/dataset_audit_AI_assisted/README.md) document the work. | Export the audit conversation and any separate Codex sessions used for audit implementation or verification. |
| Exploratory experiment | [Shared link](exploratory_experiment/shared_conversation.txt) for the original exploratory experiment. | Export the full conversation and identify the run it covers from the original session. |
| Craving-model sweep | [Shared link](craving_model_sweep/shared_conversation.txt) and [sweep review](../06_experiments/runs/exploratory_sweep_20261203/review.md) for the regularization, feature selection, PCA, and stopping-rule exploration. | Export the full sweep conversation and any separate sessions used to implement or verify the sweep. |
| Repository integration | [Shared link](repository_integration/shared_conversation.txt) for updating the repository from the `work/andres` folder. | Export the complete integration conversation. |
| Codex implementation | [Transcript folder](implementation/) for sessions on shared data preparation and modeling code. [Preparation guide](../05_data_preparation/README.md) | Add the implementation sessions. |
| Codex experimentation | [Transcript folder](model_experimentation/) for sessions on the first-fold trial, tuning, predictor comparisons, participant Ridge pilot, and frozen evaluation. [Experiment index](../06_experiments/README.md) | Add the experiment sessions. The exploratory experiment and sweep already have entries above. |
| Codex verification | [Transcript folder](verification/) for sessions on data provenance, reproducibility, independent scoring, and numerical checks. [Provenance guide](../../../data/provenance_AI_assisted/README.md) and [Frozen-run checks](../06_experiments/runs/final_20261203/verification.json) | Add the verification sessions. |
| Codex report preparation | [Transcript folder](report_preparation/) for sessions on drafting, figures and tables, and report integration and checks. [Report guide](../../../report/README.md) and [Asset generator](../../../src/build_milestone4_assets.py) | Add the report and asset preparation sessions. |

The saved transcripts retain their original text, including historical paths and attachment labels. Use the related-work record in the index for the current location of the prior-work transcript's historical repository link. The prompt files linked in the index follow the order in which the transcripts reference them.

## Add a transcript

1. Export the relevant session from the original ChatGPT or Codex account or workspace. Check all user and assistant turns against the source. Include the referenced attachments and retain visible command results that document the project work. Record any gaps and keep the status partial while they remain unresolved.
2. Save one copy in the folder for its primary activity. Use a descriptive name such as `codex_data_preparation_transcript.md`. Record the session title, date if known, and source alongside the file. If the same session covers another activity, link to the same file from that entry.
3. Review each export and attachment for credentials and private information before sharing it. Keep sensitive originals private, document any redactions in the submission copy, and use a course-approved private channel for material that requires restricted access.
4. Update the index with the local transcript link and its verified status. Keep the original share and attachment files as provenance.
