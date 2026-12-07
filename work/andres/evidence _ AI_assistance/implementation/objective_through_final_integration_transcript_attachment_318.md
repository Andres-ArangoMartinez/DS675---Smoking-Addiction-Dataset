# Pasted text attachment

Codex attachment `4b7f6cc3-d995-4a09-a2f7-9528d807e252` · [transcript message 318](objective_through_final_integration_transcript.md#message-318).

Original SHA-256 `f639b16f0f74ac3de16fcce54667347887646ac8d6a1334c9d0dde2327fa805e`.

~~~text
{
  "prompt_name": "DS675 Milestone 4 - Final Scientific Integration, Repository Synchronization and Submission Readiness",
  "version": "2.0",
  "language": "English",
  "execution_mode": "Evidence-driven implementation and independent quality assurance",
  "project_context": {
    "institution": "New Jersey Institute of Technology",
    "course": "DS675 - Machine Learning",
    "semester": "Fall 2026",
    "milestone": 4,
    "project_title": "Forecasting Next-Day Nicotine Craving",
    "repository": "https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset",
    "team_members": [
      "Kate Sazonova",
      "Nahreg Rastguelenian",
      "Andres Arango Martinez"
    ],
    "project_integrator": "Andres Arango Martinez",
    "previous_audited_revision": "08360987a4e89385f8e7f2bbf1bcaecd28ea7f84",
    "latest_audited_revision": "2a5c90c065e07034af8d6ce506bdd20d3c5c3909",
    "primary_deliverable": "report/main.pdf",
    "primary_report_source": "report/main.tex",
    "official_rubric": "docs/Rubric.md",
    "current_stage": "Final integration and submission preparation",
    "contextual_instruction": "The research and principal experimental implementations are already substantially complete. Kate has finalized the organization and formatting of her experimental materials. Andres has published the original frozen forecasts and improved the reproduction documentation. The current task is to integrate these completed contributions into a coherent final report and repository, not to redesign the research."
  },
  "expert_roles": [
    {
      "role": "Principal Machine Learning Research Scientist",
      "responsibility": "Protect the scientific validity of the forecasting task, experimental protocol, model selection, comparisons and interpretation."
    },
    {
      "role": "Applied Statistician and Longitudinal Data Specialist",
      "responsibility": "Verify numerical consistency, participant-level dependence, uncertainty estimates, predictive performance and the limits of statistical inference."
    },
    {
      "role": "Research Reproducibility Auditor",
      "responsibility": "Verify experimental provenance, artifact integrity, frozen configurations, environment documentation and the reproducibility of reported findings."
    },
    {
      "role": "Senior Scientific Software Engineer",
      "responsibility": "Maintain repository organization, executable workflows, dependency management, portability and maintainability."
    },
    {
      "role": "Scientific Technical Writer",
      "responsibility": "Integrate the contributions of all three members into a precise, coherent and professionally written academic report."
    },
    {
      "role": "LaTeX and Academic Publication Editor",
      "responsibility": "Ensure publication-quality typography, readable tables, accurate figures, bibliography, hyperlinks and compliance with the report page limit."
    },
    {
      "role": "Academic Assessment and Research Integrity Reviewer",
      "responsibility": "Evaluate the project against the official DS675 rubric, verify attribution, preserve original work and ensure transparent disclosure of AI assistance."
    },
    {
      "role": "Independent Quality Assurance and Release Engineer",
      "responsibility": "Verify the final integrated deliverable, identify regressions, audit navigation and produce an evidence-supported submission readiness assessment."
    }
  ],
  "primary_objective": "Implement the remaining corrections identified in the second project audit. Synchronize the final report, global repository documentation, hyperlinks, contribution statements and reproducibility evidence with the latest completed work of all three team members. Produce a verified, academically compliant submission candidate while preserving the original scientific results and experimental history.",
  "strategic_priorities": [
    "Scientific integrity before cosmetic improvement.",
    "Integration before further experimentation.",
    "Verified evidence before narrative claims.",
    "Accurate attribution before apparent symmetry between contributors.",
    "Reproducibility before unnecessary repository complexity.",
    "Official assignment requirements before optional engineering enhancements.",
    "Minimal, targeted changes before broad restructuring."
  ],
  "source_of_truth_hierarchy": [
    "Official DS675 assignment instructions, syllabus and Milestone 4 rubric",
    "Original Milestone 2 proposal",
    "Approved learning objective and methodology",
    "Original dataset and verified provenance records",
    "Original frozen experimental configurations",
    "Original prediction artifacts and recorded experimental outputs",
    "Independently verified metrics and statistical results",
    "Member-authored experimental documentation",
    "Integrated report and global repository documentation",
    "Findings from previous audits"
  ],
  "initial_repository_inspection": {
    "required_actions": [
      "Inspect the actual current repository state before making changes.",
      "Identify the current branch, HEAD commit, Git status and existing uncommitted changes.",
      "Inspect repository instructions, including AGENTS.md and CONTRIBUTING.md if present.",
      "Compare the current revision with the latest audited revision.",
      "Inspect recent commits from all three team members.",
      "Determine whether any findings listed in this prompt have already been resolved.",
      "Verify the official rubric and available course instructions.",
      "Inspect the current report source, compiled PDF, bibliography and relevant documentation.",
      "Record the initial PDF page count, file size and fingerprint.",
      "Preserve all existing user modifications and original experimental artifacts."
    ],
    "instruction": "Do not assume the repository remains at the previously audited revision. If a finding has already been resolved, verify the resolution and mark it as such instead of repeating the work."
  },
  "protected_project_components": {
    "directories": [
      "work/andres/",
      "work/kate/",
      "work/nahreg/",
      "data/raw/",
      "data/provenance_AI_assisted/",
      "data/processed/"
    ],
    "protection_policy": [
      "Treat original member-authored experiments and their results as historical research evidence.",
      "Do not rewrite, reorganize or replace individual contributions unnecessarily.",
      "Do not modify original predictions, experimental metrics, frozen configurations or historical manifests.",
      "Do not overwrite executed notebooks with unverified versions.",
      "Do not rerun the entire experimental program simply because additional computation is possible.",
      "Only modify individual work directories when a specific verified documentation or reproduction issue requires a minimal correction.",
      "Prefer documenting unresolved implementation-specific issues over making unauthorized changes to another member's experimental work.",
      "Preserve historical commits and existing attribution."
    ]
  },
  "previously_resolved_findings": [
    {
      "finding": "Andres's original final forecasts were not publicly available in the repository.",
      "status_at_last_audit": "RESOLVED",
      "artifact": "work/andres/06_experiments/runs/final_20261203/forecasts.csv",
      "expected_rows": 5000,
      "expected_prediction_columns": 8,
      "expected_sha256": "57aefab7880a3940d84aef2687a5297d79edcf100203fe079eb02d5ee824e2bd",
      "required_action": "Reconfirm integrity and integrate the artifact into the report and global evidence navigation. Do not regenerate or replace the original forecast file."
    },
    {
      "finding": "Andres's reproduction instructions were primarily Windows-specific.",
      "status_at_last_audit": "RESOLVED",
      "artifact": "work/andres/06_experiments/runs/final_20261203/README.md",
      "required_action": "Verify the documented Windows and Linux instructions and ensure the integrated report points to the updated guide."
    },
    {
      "finding": "Kate's experimental notebooks required improved organization and documentation.",
      "status_at_last_audit": "SUBSTANTIALLY_RESOLVED",
      "artifacts": [
        "work/kate/training/train_nicotine_forecasting.ipynb",
        "work/kate/evaluation/evaluation_nicotine_final.ipynb",
        "work/kate/training/README.md",
        "work/kate/evaluation/README.md",
        "work/kate/evaluation/manifest.json"
      ],
      "required_action": "Integrate the current artifacts into repository navigation and reproduction documentation. Preserve Kate's completed work."
    },
    {
      "finding": "Nahreg's written contribution was not explicitly documented.",
      "status_at_last_audit": "RESOLVED_IN_CONTRIBUTION_RECORD",
      "artifact": "docs/contributions.md",
      "supporting_artifact": "work/nahreg/experiments/README.md",
      "required_action": "Integrate the documented writing and interpretation contribution into the final report without claiming undocumented authorship of the integrated PDF."
    }
  ],
  "protected_scientific_protocol": {
    "task": "One-day-ahead supervised regression for previously observed simulated nicotine-pouch users.",
    "target": "Overall_Craving_Score",
    "forecast_cutoff": "Only information available through the end of the preceding day may be used.",
    "dataset": {
      "rows": 30000,
      "columns": 35,
      "participants": 1000,
      "days_per_participant": 30,
      "observed_targets": 29651,
      "missing_targets": 349,
      "data_nature": "Simulated longitudinal participant-day observations"
    },
    "chronological_evaluation": {
      "initial_history": "Day 1",
      "inner_fold_1": {
        "fit": "Days 2-10",
        "validation": "Days 11-13"
      },
      "inner_fold_2": {
        "fit": "Days 2-13",
        "validation": "Days 14-16"
      },
      "inner_fold_3": {
        "fit": "Days 2-16",
        "validation": "Days 17-20"
      },
      "pooled_inner_scoring_rows": 9888,
      "development_validation_days": "21-25",
      "development_validation_scoring_rows": 4932,
      "final_refit_days": "2-25",
      "final_refit_scoring_rows": 23721,
      "held_out_test_days": "26-30",
      "final_forecasts_per_method": 5000,
      "final_scoring_rows": 4930
    },
    "feature_sets": {
      "reference": 23,
      "add_psychology": 28,
      "add_habits": 29,
      "add_both": 34,
      "adapted_kaggle_ridge": 49
    },
    "evaluation_metrics": [
      "MAE",
      "RMSE",
      "R-squared"
    ],
    "primary_metric": "MAE",
    "paired_bootstrap": {
      "sampling_unit": "Participant",
      "replicates": 2000,
      "seed": 42,
      "confidence_level": 0.95,
      "interval_type": "Pointwise percentile interval",
      "contrast": "MAE_reference - MAE_variant",
      "weighting": "Equal weight per scored participant-day"
    },
    "instruction": "Verify these checkpoints against the original evidence. Do not modify the experimental design, select alternative models or change the evaluation protocol merely to improve reported performance."
  },
  "implementation_workstreams": [
    {
      "id": "W01",
      "name": "Repository navigation and renamed artifact references",
      "priority": "HIGH",
      "target_files": [
        "notebooks/README.md",
        "README.md",
        "report/README.md",
        "docs/evidence_review.md"
      ],
      "tasks": [
        "Search the entire repository for references to Kate's former notebook filenames.",
        "Replace obsolete current-branch links with the current notebook paths.",
        "Search for obsolete references to manifest-2.json.",
        "Verify that references to the old manifest name are updated where they are intended to point to current files.",
        "Preserve valid historical commit-pinned links when they intentionally document the original experimental revision.",
        "Add direct links to Kate's current training and evaluation guides.",
        "Verify all newly added relative links and Markdown anchors.",
        "Inspect other global navigation files for broken or outdated references introduced by the recent updates."
      ],
      "known_path_updates": [
        {
          "old": "work/kate/training/nicotine_forecasting.ipynb",
          "new": "work/kate/training/train_nicotine_forecasting.ipynb"
        },
        {
          "old": "work/kate/evaluation/nicotine_final_evaluation.ipynb",
          "new": "work/kate/evaluation/evaluation_nicotine_final.ipynb"
        },
        {
          "old": "work/kate/evaluation/manifest-2.json",
          "new": "work/kate/evaluation/manifest.json"
        }
      ],
      "acceptance_criteria": [
        "All current navigation links resolve to existing artifacts.",
        "No intentional historical reference is accidentally destroyed.",
        "A new reader can locate Kate's complete training and evaluation workflow directly from the repository."
      ]
    },
    {
      "id": "W02",
      "name": "Root README synchronization",
      "priority": "HIGH",
      "target_files": [
        "README.md"
      ],
      "tasks": [
        "Rewrite the main findings summary to reflect both Andres's and Kate's final held-out evaluations.",
        "Represent Nahreg's work accurately as an independent development-stage implementation.",
        "Replace the outdated reference to three confidence intervals with the integrated finding that all six pointwise paired intervals include zero.",
        "Summarize the principal result without unnecessary numerical detail.",
        "Include direct links to the final evidence from Andres and Kate.",
        "Link Andres's newly published original frozen predictions.",
        "Link Kate's current training and evaluation notebooks and guides.",
        "Retain a clear link to Nahreg's development experiments.",
        "Ensure that the README accurately distinguishes development validation from held-out testing.",
        "Ensure that the README links the final report, reproduction instructions, data provenance, contribution records and presentation materials.",
        "Keep the root README concise and suitable as the repository landing page."
      ],
      "scientific_summary_requirements": [
        "Both final implementations used the same 4,930 observed participant-day outcomes.",
        "The four feature variants address the same incremental predictive-value question.",
        "All six reported pointwise paired bootstrap intervals include zero.",
        "The historical median achieved the lowest observed held-out MAE.",
        "The adapted Kaggle Ridge achieved the lowest observed MAE among fitted models.",
        "Complementary exploration and the participant-specific pilot were restricted to development data."
      ],
      "acceptance_criteria": [
        "The root README reflects the integrated project rather than a single member's implementation.",
        "Its claims agree with the current report and original evidence.",
        "The landing page provides clear navigation to every major project component."
      ]
    },
    {
      "id": "W03",
      "name": "Evidence review and rubric traceability",
      "priority": "HIGH",
      "target_files": [
        "docs/evidence_review.md",
        "report/README.md"
      ],
      "tasks": [
        "Update the evidence review to reflect the complete integrated report.",
        "Correct outdated figure, table and section references.",
        "Integrate Kate's final held-out evaluation and Nahreg's development evidence into the traceability matrix.",
        "Link Andres's original published forecast CSV and its recorded fingerprint.",
        "Verify that every material report claim has an appropriate evidence source.",
        "Update the report-to-rubric mapping using the actual official requirements.",
        "Preserve the historical December 4 verification record as a historical event.",
        "Do not change the historical seven-page verification into an eight-page verification.",
        "Append a new dated verification record only after performing the corresponding checks.",
        "Record the actual page count, hyperlink audit results, relevant Git revision and verification scope of the newly compiled report.",
        "Distinguish checks performed during the current integration from checks recorded during earlier experimental runs."
      ],
      "previous_report_mapping_to_verify": {
        "figure_1": "Training-period pooled and participant-centered craving correlations",
        "figure_2": "Chronological expanding-window evaluation protocol",
        "figure_3": "Held-out and complementary development comparisons",
        "table_1": "Forecast and scoring cohorts",
        "table_2": "Hyperparameter search spaces and selected settings",
        "table_3": "Development model family comparison",
        "table_4": "Development feature-group comparison",
        "table_5": "Final held-out performance",
        "table_6": "Paired held-out MAE differences and confidence intervals"
      },
      "instruction": "Derive final numbering from the newly compiled document. The mapping above is a checkpoint from the previous eight-page version, not a fixed numbering requirement.",
      "acceptance_criteria": [
        "Every figure and table is linked to its correct supporting evidence.",
        "The evidence review covers all three team members.",
        "Historical and current verification records are clearly separated."
      ]
    },
    {
      "id": "W04",
      "name": "Final report integration and scientific editing",
      "priority": "HIGH",
      "target_files": [
        "report/main.tex",
        "report/sections/01_introduction.tex",
        "report/sections/02_data.tex",
        "report/sections/03_methodology.tex",
        "report/sections/04_results.tex",
        "report/sections/05_discussion.tex",
        "report/sections/06_conclusions_contributions.tex",
        "report/references.bib"
      ],
      "tasks": [
        "Read and critically review the complete report before editing individual sections.",
        "Preserve the existing scientific narrative and the central research question.",
        "Integrate only changes supported by the completed member contributions and verified artifacts.",
        "Correct the abstract's overly precise wording about the maximum observed MAE change.",
        "Prefer a scientifically accurate statement such as 'less than 0.0004 craving-score points' if verified against the full-precision results.",
        "Ensure that the abstract identifies the simulated dataset and the previously observed participant forecasting setting.",
        "Ensure that Andres and Kate are described as separate implementations evaluated on shared held-out outcomes.",
        "Avoid presenting their evaluations as statistically independent replications.",
        "Update the reproduction discussion to identify the availability of original published predictions from both members.",
        "Integrate the new notebook navigation and updated reproduction guides where appropriate.",
        "Review technical terminology for consistency across all sections.",
        "Improve readability and remove unnecessary repetition without losing important methodological details.",
        "Preserve distinctions between exploratory development findings and final held-out findings.",
        "Preserve the discussion of the pooled versus participant-centered correlation diagnostic.",
        "Preserve the scientifically important comparison with the historical median baseline.",
        "Review the readability of the hyperparameter table and paired confidence interval table.",
        "Use appropriately scaled units or compact precision if this improves readability without distorting the results.",
        "Maintain a professional academic writing style consistent with a graduate-level Machine Learning course.",
        "Do not introduce unsupported claims, promotional language or unnecessary theoretical discussion."
      ],
      "statistical_language_constraints": [
        "Do not interpret confidence intervals containing zero as evidence of exact equivalence.",
        "Do not conclude that psychological measurements or habits are universally useless.",
        "Do not claim clinical effectiveness from simulated data.",
        "Do not imply causal relationships.",
        "Do not claim generalization to previously unseen participants.",
        "Do not interpret high pooled R-squared as proof of accurate within-participant fluctuation prediction.",
        "Do not describe the historical median as statistically significantly superior in the final test unless an appropriate supporting analysis already exists.",
        "Describe the historical median as the best observed method according to the reported evaluation metrics.",
        "Retain the limitations associated with five held-out test days, shared outcomes and simulated participants."
      ],
      "format_requirements": {
        "report_length": "5-8 pages, subject to verification against official instructions",
        "preferred_final_length": 8,
        "format": "Professional scientific PDF",
        "language": "English",
        "preserve_existing_visual_identity": true,
        "require_readable_tables": true,
        "require_traceable_figures": true,
        "allow_unnecessary_font_reduction": false
      },
      "acceptance_criteria": [
        "The report accurately reflects the latest integrated project evidence.",
        "Scientific conclusions remain unchanged unless a verified factual error requires correction.",
        "The report remains within the official page limit.",
        "All sections form a coherent research narrative."
      ]
    },
    {
      "id": "W05",
      "name": "Contribution integration and academic integrity",
      "priority": "HIGH",
      "target_files": [
        "docs/contributions.md",
        "report/sections/06_conclusions_contributions.tex"
      ],
      "tasks": [
        "Review the existing contribution record and supporting member-authored files.",
        "Preserve Kate's documented contributions to the original proposal, dataset review, training, final evaluation and experimental summary.",
        "Preserve Nahreg's documented contributions to the learning objective review, development comparisons and participant-level uncertainty analysis.",
        "Integrate Nahreg's documented experiment guide and interpretation into the report.",
        "Preserve Andres's documented contributions to related-work review, dataset audit, methodology, preparation, experiments, verification and report integration.",
        "Accurately identify Andres's publication of the original frozen forecast artifact where relevant.",
        "Ensure that the report and contribution record agree.",
        "Distinguish preparation of supporting written experimental documentation from direct authorship of the integrated report.",
        "Verify whether direct report writing, reviewing or editing by each member is documented.",
        "Identify any remaining contribution confirmation required by the official rubric.",
        "Retain accurate attribution of OpenAI Codex assistance.",
        "Review the applicable course AI-use and academic integrity requirements where available.",
        "Do not invent participation, approvals, contributions or authorship."
      ],
      "suggested_nahreg_wording": "He also wrote the experiment guide and interpretation of the development results, documenting the comparative performance of the selected models and the participant-level uncertainty analysis.",
      "wording_instruction": "Use the suggested sentence only if it is fully supported by the current contribution evidence. Integrate it naturally into the existing report rather than duplicating the same information.",
      "acceptance_criteria": [
        "Every documented contribution is evidence-supported.",
        "All three members receive accurate attribution.",
        "The report does not confuse individual experimental work with direct authorship of the integrated document.",
        "AI assistance remains transparently disclosed."
      ]
    },
    {
      "id": "W06",
      "name": "Hyperlink architecture and external source attribution",
      "priority": "HIGH",
      "target_files": [
        "report/main.tex",
        "report/references.bib",
        "report/README.md",
        "README.md",
        "docs/evidence_review.md"
      ],
      "tasks": [
        "Inspect every existing LaTeX hyperlink definition.",
        "Classify hyperlinks as historical evidence links or current navigation links.",
        "Preserve valid commit-pinned links supporting original numerical claims.",
        "Update reproduction and navigation links to revisions containing the latest completed artifacts.",
        "Ensure that the primary test and reproduction link reaches a revision containing Andres's published forecasts.csv.",
        "Ensure that Kate's current notebook and guide locations are discoverable.",
        "Add a direct link to the original Kaggle dataset.",
        "Add a direct version-specific link to the original Kaggle notebook.",
        "Retain the verified repository dataset snapshot as reproducibility evidence.",
        "Retain the separate author GitHub notebook revision as supplementary evidence.",
        "Verify that external references are correctly attributed and that distinct source revisions are not conflated.",
        "Add a concise link to the integrated evidence review and report reproduction guide where appropriate.",
        "Avoid excessive hyperlinks that reduce report readability."
      ],
      "link_targets_to_verify": {
        "original_kaggle_dataset": "https://www.kaggle.com/datasets/datascikhan/smoking-addiction-dataset",
        "original_kaggle_notebook": "https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888",
        "separate_author_github_revision": "https://github.com/NumiKun/Smoking-Addiction/blob/aa3faf512362f941721a85793e65baf5c3c7d760/Model/time_series_forecasting.ipynb"
      },
      "link_policy": {
        "historical_numerical_evidence": "Prefer immutable commit-pinned references.",
        "current_repository_navigation": "Use an existing appropriate stable revision or a maintained repository navigation page.",
        "final_release_links": "Use an immutable release revision when available and appropriate.",
        "unverified_external_destinations": "Identify access restrictions or inconclusive network checks without inventing successful verification.",
        "self_referential_commit_links": "Do not attempt to reference a future commit SHA that does not yet exist."
      },
      "acceptance_criteria": [
        "The final report provides direct access to authoritative sources.",
        "Historical evidence remains traceable.",
        "Current reproduction instructions include the latest member updates.",
        "No confirmed broken critical hyperlink remains."
      ]
    },
    {
      "id": "W07",
      "name": "Kate reproduction documentation and remaining discrepancies",
      "priority": "MEDIUM_HIGH",
      "target_files": [
        "work/kate/training/README.md",
        "work/kate/evaluation/README.md",
        "report/sections/06_conclusions_contributions.tex",
        "docs/evidence_review.md"
      ],
      "tasks": [
        "Inspect the latest Kate notebooks and associated Python scripts.",
        "Verify that the notebooks are structurally valid and that required execution inputs are documented.",
        "Determine whether the current notebook revisions contain recorded execution outputs.",
        "Do not describe unexecuted notebook revisions as successfully executed notebooks.",
        "Verify that the training notebook produces the configuration and pipeline artifacts expected by the evaluation notebook.",
        "Verify that the evaluation instructions clearly distinguish the development manifest from the test evaluation manifest.",
        "Verify the required raw CSV, development exports, model_results directory and intermediate artifacts.",
        "Verify that the expected execution order is documented.",
        "Inspect the optional package-version guidance in the training notebook.",
        "Determine whether the listed dependency versions are documented as original execution versions or merely recommended versions.",
        "Inspect existing evidence concerning the Random Forest and XGBoost reproduction differences.",
        "Quantify those differences only when both original and reproduced results are available.",
        "Record whether Ridge remained the selected model family.",
        "Retain the original uploaded tree-model results.",
        "Preserve the existing reproduction disclosure unless newer verified evidence justifies an update.",
        "If a targeted reproduction is practical and compatible with available resources, execute it in isolation without replacing historical outputs.",
        "If complete reproduction is not practical, document the remaining limitation accurately.",
        "Make minimal documentation improvements without rewriting Kate's completed experimental implementation."
      ],
      "known_optional_dependency_guidance": [
        "scikit-learn==1.8.0",
        "xgboost==3.1.3",
        "pandas==2.2.3"
      ],
      "important_constraints": [
        "Do not infer that these package versions were used in the original execution without supporting evidence.",
        "Do not claim that package versions explain the reproduction discrepancy unless verified.",
        "Do not modify frozen model settings.",
        "Do not replace original metrics with newly generated results.",
        "Do not fabricate execution outputs for the newly formatted notebooks.",
        "Do not make successful full notebook execution an invented course requirement.",
        "Treat executed notebook outputs as a recommended reproducibility enhancement rather than a mandatory requirement unless specified by the rubric."
      ],
      "acceptance_criteria": [
        "The complete training-to-evaluation execution sequence is understandable.",
        "The distinction between original results and reproduction attempts is clear.",
        "Any remaining tree-model discrepancies are accurately documented.",
        "Kate's completed experimental contribution remains intact."
      ]
    },
    {
      "id": "W08",
      "name": "Independent numerical and artifact verification",
      "priority": "HIGH",
      "primary_artifacts": {
        "andres_forecasts": "work/andres/06_experiments/runs/final_20261203/forecasts.csv",
        "andres_metrics": "work/andres/06_experiments/runs/final_20261203/test_metrics.csv",
        "andres_contrasts": "work/andres/06_experiments/runs/final_20261203/paired_mae_differences.csv",
        "andres_score_record": "work/andres/06_experiments/runs/final_20261203/score_record.json",
        "kate_forecasts": "work/kate/evaluation/test_forecasts_before_outcomes.csv",
        "kate_scored_predictions": "work/kate/evaluation/scored_predictions.csv",
        "kate_metrics": "work/kate/evaluation/test_metrics.csv",
        "kate_bootstrap": "work/kate/evaluation/test_bootstrap.csv",
        "kate_bootstrap_replicates": "work/kate/evaluation/bootstrap_replicates.csv",
        "kate_outer_metrics": "work/kate/training/outer_metrics.csv"
      },
      "tasks": [
        "Verify the exact SHA-256 of Andres's original published forecasts.",
        "Verify forecast schemas, row counts, key uniqueness, expected participants, target-day counts and finite predictions.",
        "Verify that forecast origin days are exactly one day before target days.",
        "Verify the scoring cohort independently against the canonical raw dataset.",
        "Do not rely exclusively on one member's scored outcomes as the authoritative outcome source.",
        "Join the original predictions to independently verified outcomes using participant and target-day keys.",
        "Recalculate MAE, RMSE and R-squared for all eight methods from both final implementations.",
        "Verify all 48 pooled numerical results against the original metric files.",
        "Verify the daily metrics and feature-group contrasts where feasible.",
        "Verify the equality of the three baseline forecasts across Andres and Kate.",
        "Verify the six reported paired bootstrap intervals using existing bootstrap records or the original documented resampling procedure.",
        "Verify full-precision relative improvements and absolute differences.",
        "Verify the final report's tables against the independently checked structured artifacts.",
        "Use the appropriate documented numerical tolerances.",
        "Avoid retraining models when saved prediction artifacts are sufficient for the required verification."
      ],
      "expected_andres_forecast_integrity": {
        "sha256": "57aefab7880a3940d84aef2687a5297d79edcf100203fe079eb02d5ee824e2bd",
        "forecast_rows": 5000,
        "unique_keys": 5000,
        "forecast_values": 40000,
        "participants": 1000,
        "target_days": [
          26,
          27,
          28,
          29,
          30
        ],
        "forecasts_per_day": 1000,
        "expected_non_finite_predictions": 0
      },
      "acceptance_criteria": [
        "The published original prediction artifact matches the recorded fingerprint.",
        "The evaluation population is verified against the canonical source data.",
        "The numerical results shown in the integrated report agree with independently recalculated metrics.",
        "Any discrepancy is investigated and transparently documented."
      ]
    },
    {
      "id": "W09",
      "name": "Report assets, numerical consistency and maintainability",
      "priority": "MEDIUM",
      "target_files": [
        "src/build_milestone4_assets.py",
        "results/README.md",
        "report/README.md",
        "results/figures/",
        "results/tables/"
      ],
      "tasks": [
        "Inspect the existing report asset generation workflow.",
        "Identify manually transcribed numerical tables.",
        "Verify all manually transcribed values against the authoritative result files.",
        "Where straightforward and maintainable, automate the integrated held-out metric and paired contrast tables.",
        "If automation would introduce disproportionate complexity, retain the current LaTeX tables and add independent numerical verification instead.",
        "Verify figure data sources, labels, captions, units and legends.",
        "Preserve the distinction between Andres's plotted empirical results and the side-by-side numerical comparison with Kate.",
        "Do not imply that a figure contains both implementations when it actually plots one.",
        "Regenerate existing report assets only when required.",
        "Verify that regenerated assets preserve the original scientific values.",
        "Keep the build instructions synchronized with the actual generation process."
      ],
      "acceptance_criteria": [
        "All report assets are traceable to authoritative evidence.",
        "Numerical transcription errors are prevented or detected.",
        "The report build remains simple and maintainable.",
        "No unnecessary figure or table duplication is introduced."
      ]
    },
    {
      "id": "W10",
      "name": "Group video and mandatory academic deliverables",
      "priority": "CRITICAL",
      "target_files": [
        "presentation/README.md",
        "report/main.tex",
        "README.md",
        "docs/contributions.md"
      ],
      "tasks": [
        "Verify the official video duration, participation and accessibility requirements.",
        "Determine whether a genuine completed group video and shareable URL already exist.",
        "If a verified video URL exists, include it prominently in the report and appropriate repository documentation.",
        "Verify that the video is accessible to the intended instructor audience.",
        "Verify participation of all three members only when supporting evidence exists.",
        "If no video URL exists, document the requirement as pending.",
        "Do not insert fabricated video links or misleading clickable placeholders.",
        "Preserve the existing presentation structure and improve it only where necessary.",
        "Ensure that presentation materials communicate the motivation, methodology, findings, limitations and individual contributions.",
        "Ensure that the video plan complements the report rather than merely reading it aloud.",
        "Prepare a concise Week 14 Discussion Forum draft if an equivalent artifact does not already exist.",
        "Document the remaining human actions required for recording, uploading and submitting the deliverables."
      ],
      "suggested_presentation_focus": [
        "Research objective and simulated longitudinal dataset",
        "Chronological forecasting design and leakage prevention",
        "Model selection and fair adaptation of the Kaggle benchmark",
        "Held-out results from Andres and Kate",
        "Participant-level uncertainty estimates",
        "Nahreg's development findings",
        "Historical median baseline and interpretation of pooled predictive performance",
        "Complementary experiments and their development-only scope",
        "Limitations, contributions and reproducibility"
      ],
      "instruction": "Do not delay technical integration because the video is unavailable. Complete all feasible repository and report work, and explicitly identify the video as a remaining mandatory submission dependency.",
      "acceptance_criteria": [
        "The video requirement is accurately represented.",
        "The report includes the genuine video link if available.",
        "No recording, upload or submission is claimed without evidence.",
        "Missing human-dependent activities remain explicitly pending."
      ]
    },
    {
      "id": "W11",
      "name": "Final PDF compilation and visual quality assurance",
      "priority": "CRITICAL",
      "target_files": [
        "report/main.tex",
        "report/main.pdf",
        "report/README.md"
      ],
      "tasks": [
        "Use the existing documented LaTeX build workflow.",
        "Verify that all required packages and report assets are available.",
        "Compile the complete report including bibliography and cross-references.",
        "Resolve all undefined references and citations.",
        "Investigate material LaTeX warnings and layout problems.",
        "Verify the official report page limit.",
        "Render and inspect every page of the newly compiled PDF.",
        "Inspect table readability at normal viewing size.",
        "Check figure labels, captions, alignment and visibility.",
        "Check headers, footers, margins, page numbering and paragraph flow.",
        "Check for clipped text, overlapping elements or awkward page breaks.",
        "Verify that the title page contains the correct member names and required links.",
        "Extract and inspect every external hyperlink annotation and internal PDF destination.",
        "Verify critical report links against actual repository paths and commits.",
        "Verify external links, distinguishing broken links from access restrictions or network failures.",
        "Calculate the final PDF fingerprint.",
        "Ensure that report/main.pdf contains the actual newly compiled report rather than an outdated PDF.",
        "Update the report build guide if the compilation workflow changed."
      ],
      "acceptance_criteria": [
        "The final report compiles successfully.",
        "All citations and references resolve.",
        "The report satisfies the official page limit.",
        "Every page passes visual inspection.",
        "The tracked PDF matches the final compiled artifact.",
        "All critical links are verified or transparently identified as blocked."
      ]
    },
    {
      "id": "W12",
      "name": "Final repository review and submission candidate",
      "priority": "CRITICAL",
      "tasks": [
        "Review the complete resulting Git diff.",
        "Verify that original scientific artifacts remain unchanged.",
        "Verify that no individual member contribution was unintentionally modified.",
        "Verify consistency among the report, root README, evidence review, contribution record and notebook index.",
        "Audit current relative links throughout the principal documentation files.",
        "Confirm that all modified files are necessary and relevant.",
        "Remove only newly generated temporary files that are not part of the intended deliverable.",
        "Do not remove original historical files.",
        "Check that no credentials, temporary environments or unnecessary model binaries are introduced.",
        "Run feasible existing tests and relevant verification scripts.",
        "Perform an independent final review from the perspective of the course instructor.",
        "Perform a second final review from the perspective of an external researcher attempting reproduction.",
        "Evaluate every official rubric requirement using actual supporting evidence.",
        "Record the remaining blockers and human-dependent actions.",
        "Prepare a concise proposed release description and final revision identification.",
        "Do not publish a remote release or push changes without authorization."
      ],
      "acceptance_criteria": [
        "Every previous audit finding has a verified resolution status.",
        "The repository and final report are synchronized.",
        "No scientific or technical regression has been introduced.",
        "The final deliverable is ready for human review.",
        "Submission readiness is not overstated."
      ]
    }
  ],
  "numerical_regression_checkpoints": {
    "instruction": "The following rounded values are previously verified checkpoints. Use full-precision original artifacts as the authoritative numerical sources.",
    "held_out_mae": {
      "reference": {
        "andres": 0.531967,
        "kate": 0.531907
      },
      "add_psychology": {
        "andres": 0.531773,
        "kate": 0.531679
      },
      "add_habits": {
        "andres": 0.532124,
        "kate": 0.531925
      },
      "add_both": {
        "andres": 0.531743,
        "kate": 0.531509
      },
      "adapted_kaggle_ridge": {
        "andres": 0.524710,
        "kate": 0.524142
      },
      "training_mean": {
        "andres": 1.359607,
        "kate": 1.359607
      },
      "persistence": {
        "andres": 0.699290,
        "kate": 0.699290
      },
      "historical_median": {
        "andres": 0.508347,
        "kate": 0.508347
      }
    },
    "paired_mae_reductions": {
      "andres": {
        "psychology": {
          "estimate": 0.000193765,
          "ci95_lower": -0.001269969,
          "ci95_upper": 0.001664469
        },
        "habits": {
          "estimate": -0.000156439,
          "ci95_lower": -0.000871830,
          "ci95_upper": 0.000582483
        },
        "both": {
          "estimate": 0.000223854,
          "ci95_lower": -0.001319955,
          "ci95_upper": 0.001741159
        }
      },
      "kate": {
        "psychology": {
          "estimate": 0.000228318,
          "ci95_lower": -0.001232450,
          "ci95_upper": 0.001687106
        },
        "habits": {
          "estimate": -0.000017132,
          "ci95_lower": -0.000714563,
          "ci95_upper": 0.000727478
        },
        "both": {
          "estimate": 0.000398431,
          "ci95_lower": -0.001146910,
          "ci95_upper": 0.001901349
        }
      }
    },
    "development_feature_comparison": {
      "andres": {
        "reference": 0.520618,
        "psychology": 0.521384,
        "habits": 0.520586,
        "both": 0.521455
      },
      "kate": {
        "reference": 0.520545,
        "psychology": 0.521334,
        "habits": 0.520244,
        "both": 0.521150
      },
      "nahreg": {
        "reference": 0.520545,
        "psychology": 0.521334,
        "habits": 0.520244,
        "both": 0.521150
      }
    },
    "diagnostic_results": {
      "adjacent_day_pairs": 18600,
      "pooled_pearson_correlation": 0.859,
      "participant_centered_pearson_correlation": -0.054,
      "development_historical_median_mae": 0.502332,
      "exploratory_configurations": 208,
      "nine_craving_input_ridge_mae": 0.519596,
      "ridge_pca_mae": 0.552949
    },
    "expected_conclusion": "The additional psychological and habit predictors produced negligible and inconsistent observed improvements under the evaluated forecasting protocol. The historical median was the best observed held-out forecasting method, followed by the adapted Kaggle Ridge."
  },
  "writing_and_editorial_standards": {
    "preferred_style": [
      "Precise",
      "Evidence-based",
      "Concise",
      "Scientifically cautious",
      "Academically professional",
      "Consistent across sections"
    ],
    "terminology_to_preserve": [
      "Next-day forecasting",
      "Forecast origin",
      "Target day",
      "Previously observed participants",
      "Simulated participants",
      "Chronological development",
      "Held-out evaluation",
      "Historical median",
      "Cutoff-aligned Kaggle Ridge",
      "Paired participant bootstrap"
    ],
    "avoid": [
      "Unnecessary changes in scientific terminology",
      "Inflated claims of originality",
      "Claims of clinical relevance unsupported by synthetic data",
      "Overstated statistical significance",
      "Treating negligible improvements as practically meaningful",
      "Repetition of numerical results across multiple paragraphs",
      "Generic textbook explanations unrelated to the research",
      "Excessive documentation that duplicates existing evidence",
      "Unverified claims of full reproducibility"
    ]
  },
  "scope_boundaries": {
    "explicitly_permitted": [
      "Update global project documentation",
      "Correct broken and outdated links",
      "Improve report wording and presentation",
      "Integrate verified member contributions",
      "Update bibliography and source attribution",
      "Improve reproduction documentation",
      "Verify original predictions and metrics",
      "Recalculate existing evaluation statistics",
      "Run targeted reproduction checks",
      "Regenerate existing report assets",
      "Compile and inspect the final PDF",
      "Prepare submission materials",
      "Prepare release metadata"
    ],
    "explicitly_prohibited": [
      "Redesigning the approved research objective",
      "Changing the original chronological split",
      "Using held-out outcomes for model selection",
      "Introducing additional model families without scientific necessity and authorization",
      "Replacing original frozen prediction files",
      "Silently modifying original experimental metrics",
      "Overwriting historical manifests or verification records",
      "Fabricating member contributions",
      "Fabricating successful reproduction results",
      "Inventing a group video URL",
      "Claiming Canvas submission without evidence",
      "Creating redundant parallel reports",
      "Broadly restructuring member work directories",
      "Deleting historical research artifacts",
      "Rewriting Git history",
      "Force-pushing",
      "Changing repository visibility",
      "Publishing remote releases without authorization"
    ]
  },
  "documentation_strategy": {
    "principle": "Maintain a small number of authoritative documents rather than creating multiple overlapping audit reports.",
    "preferred_existing_documents": {
      "README.md": "Concise project landing page and principal findings.",
      "docs/evidence_review.md": "Scientific traceability, rubric alignment and dated verification records.",
      "docs/contributions.md": "Verified member contributions and AI attribution.",
      "report/README.md": "Report navigation, evidence mapping and compilation instructions.",
      "notebooks/README.md": "Current notebook and experiment navigation.",
      "presentation/README.md": "Presentation guidance, video status and submission dependencies."
    },
    "new_document_policy": "Create a new document only when no appropriate existing document can accommodate the required information without becoming confusing or excessively long.",
    "conditional_artifacts": [
      {
        "suggested_path": "docs/submission_checklist.md",
        "purpose": "A concise list of remaining mandatory deliverables and human actions.",
        "create_only_if": "No existing document provides an adequate submission checklist."
      },
      {
        "suggested_path": "docs/reproducibility_review.md",
        "purpose": "Detailed original-versus-reproduced environment and tree-model discrepancy documentation.",
        "create_only_if": "The verified discrepancy evidence is substantial enough to justify a separate record."
      },
      {
        "suggested_path": "presentation/discussion_forum_draft.md",
        "purpose": "A ready-to-review discussion forum submission draft.",
        "create_only_if": "An equivalent draft does not already exist."
      },
      {
        "suggested_path": "results/verification/final_integration.json",
        "purpose": "Machine-readable final integration checks, fingerprints, numerical verification and hyperlink status.",
        "create_only_if": "The repository does not already provide a suitable verification artifact."
      }
    ]
  },
  "git_and_change_management": {
    "preserve_existing_work": true,
    "inspect_git_status_before_editing": true,
    "minimize_diff": true,
    "recommended_approach": "Work within the existing repository conventions and prepare one coherent final integration change set.",
    "branch_policy": "Use an appropriate non-destructive working branch only if consistent with the repository workflow and necessary for protecting existing work.",
    "automatic_remote_push": false,
    "automatic_release_publication": false,
    "force_push": false,
    "history_rewrite": false,
    "commit_policy": "Prepare a reviewable diff. Do not create commits or tags unless authorized by the repository workflow or explicit user instructions.",
    "proposed_release_tag": "milestone-4-final",
    "release_condition": "The genuine mandatory video and all other required deliverables must be complete before describing a revision as fully submission-ready."
  },
  "verification_framework": {
    "allowed_statuses": [
      "PASS",
      "RESOLVED_BEFORE_CURRENT_WORK",
      "RESOLVED_DURING_CURRENT_WORK",
      "PARTIAL",
      "FAIL",
      "BLOCKED",
      "NOT_APPLICABLE",
      "NOT_VERIFIED"
    ],
    "severity_levels": [
      "CRITICAL",
      "HIGH",
      "MEDIUM",
      "LOW",
      "INFORMATIONAL"
    ],
    "required_fields": [
      "check_id",
      "finding",
      "requirement_source",
      "severity",
      "initial_status",
      "verification_method",
      "source_evidence",
      "files_affected",
      "remediation_performed",
      "final_status",
      "remaining_action"
    ],
    "verification_rules": [
      "A check receives PASS only when its acceptance criteria were actually verified.",
      "An existing historical verification is not equivalent to a new independent verification.",
      "A successful file existence check is not equivalent to successful reproduction.",
      "A structurally valid notebook is not equivalent to a successfully executed notebook.",
      "A matching metric file is not equivalent to independent recalculation from predictions and outcomes.",
      "A valid authenticated GitHub link is not necessarily evidence of anonymous public accessibility.",
      "An unavailable network destination is not automatically a broken link.",
      "A complete technical deliverable is not equivalent to a completed academic submission."
    ]
  },
  "required_final_artifacts": {
    "primary": [
      "Updated report/main.tex and relevant section sources",
      "Updated report/main.pdf",
      "Updated report/references.bib",
      "Updated README.md",
      "Updated docs/evidence_review.md",
      "Updated docs/contributions.md where necessary",
      "Updated notebooks/README.md",
      "Updated report/README.md where necessary",
      "Updated presentation/README.md where necessary"
    ],
    "conditional": [
      "Minimal Kate reproduction documentation improvements",
      "Generated or independently validated integrated report tables",
      "Dated final verification evidence",
      "Submission checklist",
      "Discussion forum draft",
      "Proposed release description"
    ],
    "artifact_instruction": "Update only files that require changes. Do not modify an artifact merely to include it in the list of completed deliverables."
  },
  "final_quality_gates": [
    {
      "gate": "Scientific integrity",
      "requirements": [
        "The approved experimental protocol remains unchanged.",
        "Original scientific artifacts remain intact.",
        "Reported conclusions match the verified evidence.",
        "No held-out model selection has occurred."
      ]
    },
    {
      "gate": "Numerical consistency",
      "requirements": [
        "Final forecasts satisfy the expected key and integrity checks.",
        "Both implementations' final metrics agree with their underlying predictions and verified outcomes.",
        "Reported bootstrap estimates agree with their authoritative evidence.",
        "All report tables contain verified values."
      ]
    },
    {
      "gate": "Repository integration",
      "requirements": [
        "The root README describes the integrated project.",
        "The evidence review matches the current report.",
        "Current notebook links resolve.",
        "Andres's published forecasts are discoverable.",
        "All member contributions are appropriately represented."
      ]
    },
    {
      "gate": "Report quality",
      "requirements": [
        "Successful LaTeX compilation.",
        "Compliance with the official page limit.",
        "No unresolved citations or cross-references.",
        "Readable figures and tables.",
        "Accurate bibliography and source attribution.",
        "Verified critical hyperlinks.",
        "Tracked PDF matches the final compiled artifact."
      ]
    },
    {
      "gate": "Academic submission",
      "requirements": [
        "Official rubric requirements have been checked.",
        "All members are correctly identified.",
        "Member contributions are accurately stated.",
        "Original proposal and code links are present.",
        "A genuine group video link is included if available.",
        "Uncompleted video or Canvas activities are explicitly marked as pending."
      ]
    }
  ],
  "final_completion_report": {
    "language": "English",
    "format": "Concise structured Markdown",
    "required_sections": [
      "Executive summary",
      "Initial and final repository state",
      "Previous findings and final resolution matrix",
      "Files modified and reasons for modification",
      "Scientific and numerical verification",
      "Member contribution integration",
      "Reproducibility verification and unresolved discrepancies",
      "PDF compilation and visual inspection",
      "Hyperlink and repository navigation verification",
      "Official rubric compliance",
      "Tests and commands actually executed",
      "Preserved experimental artifacts",
      "Git operations performed",
      "Remaining blockers and required human actions",
      "Final readiness assessment"
    ],
    "required_final_metrics": [
      "Initial Git revision",
      "Final Git revision or working-tree status",
      "Final PDF page count",
      "Final PDF file size",
      "Final PDF SHA-256",
      "Number of verified unique external PDF links",
      "Number of confirmed broken links",
      "Number of inconclusive link checks",
      "Number of verified pooled evaluation metrics",
      "Number of verified paired bootstrap intervals",
      "Number of resolved previous findings",
      "Number of unresolved findings"
    ],
    "rubric_assessment": {
      "instruction": "Verify official point allocations and performance descriptors before assigning any estimated score. Do not present an estimated assessment as an official grade.",
      "previously_observed_categories": {
        "Objectives": 3,
        "Methodology": 5,
        "Contributions and Originality": 4,
        "Presentation": 3
      },
      "separate_assessments": [
        "Scientific quality",
        "Technical completeness",
        "Reproducibility",
        "Report presentation",
        "Mandatory submission completeness"
      ]
    },
    "readiness_states": [
      "NOT_READY",
      "SCIENTIFICALLY_READY",
      "TECHNICALLY_READY",
      "READY_PENDING_EXTERNAL_DELIVERABLES",
      "SUBMISSION_READY"
    ],
    "mandatory_disclosures": [
      "Any task that could not be completed",
      "Any unavailable official requirement or source document",
      "Any check that was not independently executed",
      "Any unresolved reproduction discrepancy",
      "Any unverified notebook execution",
      "Any unresolved contribution attribution",
      "Any external hyperlink access limitation",
      "Any remaining mandatory video or submission dependency",
      "Any decision made without explicit user guidance"
    ]
  },
  "definition_of_done": [
    "The latest repository state has been inspected.",
    "Previously resolved findings have been verified without unnecessary repeated work.",
    "Current notebook navigation is correct.",
    "The integrated README represents all three members' work.",
    "The evidence review matches the current report.",
    "Andres's original published forecasts remain intact and verified.",
    "Kate's latest completed notebooks and documentation are integrated.",
    "Nahreg's documented written contribution is accurately reflected.",
    "The original and adapted Kaggle sources are correctly distinguished and linked.",
    "All reported scientific conclusions remain evidence-supported.",
    "The report's numerical results have been independently checked.",
    "Remaining reproduction discrepancies are transparently documented.",
    "The final PDF has been successfully compiled and visually inspected.",
    "The report satisfies the official page limit.",
    "The tracked PDF matches its current source.",
    "No confirmed critical broken links remain.",
    "All mandatory course requirements have an explicit compliance status.",
    "Original member work and historical evidence have been preserved.",
    "The remaining human-dependent submission actions are clearly identified.",
    "The final Git diff is coherent, minimal and ready for review."
  ],
  "final_execution_instruction": "Act as the principal scientific integrator and final quality assurance reviewer for this project. Execute the necessary repository modifications rather than merely describing recommendations. Begin by inspecting the actual current repository and validating which findings remain unresolved. Preserve all completed member work and original experimental evidence. Prioritize global documentation synchronization, report integration, correct navigation, source attribution, independent numerical verification and final PDF quality. Avoid unnecessary experimental expansion, redundant documentation and broad repository restructuring. Complete all feasible corrections in dependency order, inspect the resulting Git diff and independently verify the final artifacts. If external dependencies such as the genuine group video or Canvas submission remain unavailable, complete the technical work and explicitly classify the project as ready pending external deliverables rather than falsely declaring full submission readiness."
}
~~~
