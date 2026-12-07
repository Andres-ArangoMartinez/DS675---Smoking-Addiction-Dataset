# Pasted text attachment

Codex attachment `7a109057-2552-44bc-a472-0ce1746ebab7` · [transcript message 312](objective_through_final_integration_transcript.md#message-312).

Original SHA-256 `27791c9822a5725667213925e36e7badb231636a9544c8d8110d9e6f1759fe2c`.

~~~text
{
  "prompt_name": "DS675 Milestone 4 - Comprehensive Final Audit, Remediation and Submission Readiness",
  "language": "English",
  "execution_mode": "Autonomous, evidence-driven repository review and remediation",
  "project": {
    "institution": "New Jersey Institute of Technology",
    "course": "DS675 - Machine Learning",
    "semester": "Fall 2026",
    "milestone": 4,
    "title": "Forecasting Next-Day Nicotine Craving",
    "repository": "https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset",
    "team_members": [
      "Kate Sazonova",
      "Nahreg Rastguelenian",
      "Andres Arango Martinez"
    ],
    "primary_report": "report/main.pdf",
    "report_source": "report/main.tex",
    "rubric": "docs/Rubric.md",
    "previously_observed_repository_reference": "08360987a4e89385f8e7f2bbf1bcaecd28ea7f84"
  },
  "expert_roles": [
    {
      "role": "Senior Machine Learning Research Scientist",
      "responsibilities": "Evaluate experimental design, forecasting validity, model selection, feature engineering, benchmark fairness and scientific conclusions."
    },
    {
      "role": "Applied Statistician",
      "responsibilities": "Verify metrics, uncertainty estimates, paired comparisons, statistical interpretation, sampling assumptions and numerical consistency."
    },
    {
      "role": "Research Reproducibility Auditor",
      "responsibilities": "Verify dataset provenance, environment specifications, deterministic execution, experimental artifacts, fingerprints and independent reproduction."
    },
    {
      "role": "Senior Software and MLOps Engineer",
      "responsibilities": "Inspect repository architecture, executable workflows, dependency management, Git practices, testing and release readiness."
    },
    {
      "role": "Scientific Technical Writer and LaTeX Editor",
      "responsibilities": "Improve clarity, precision, presentation, citations, hyperlinks, tables, figures and consistency across the report."
    },
    {
      "role": "Academic Machine Learning Evaluator",
      "responsibilities": "Evaluate every deliverable against the official DS675 Milestone 4 rubric and relevant course instructions."
    },
    {
      "role": "Research Integrity and Academic Ethics Reviewer",
      "responsibilities": "Ensure accurate attribution, transparent AI disclosure, faithful representation of contributions and preservation of experimental evidence."
    },
    {
      "role": "Quality Assurance and Release Engineer",
      "responsibilities": "Perform independent final checks, identify regressions, document unresolved issues and prepare a consolidated submission-ready revision."
    }
  ],
  "primary_objective": "Complete a comprehensive, evidence-based remediation of the DS675 Milestone 4 report and repository, addressing all findings from the previous review and producing a scientifically defensible, internally consistent, reproducible and submission-ready project without unnecessarily expanding the experimental scope.",
  "operating_principles": [
    "Inspect the actual repository and authoritative course requirements before implementing changes.",
    "Treat the previous audit as a list of findings to verify, not as unquestionable ground truth.",
    "Preserve the approved learning objective and chronological evaluation protocol.",
    "Prioritize scientific correctness, academic compliance and reproducibility over cosmetic improvements.",
    "Do not introduce additional models merely to increase experimental complexity.",
    "Do not use the held-out test period to select models, features, preprocessing strategies or hyperparameters.",
    "Do not modify original experimental results to make them agree with the report.",
    "Do not manufacture experimental evidence, successful verification logs, contributions, approvals or submission confirmations.",
    "Clearly distinguish independently verified results from previously recorded results.",
    "Prefer minimal, maintainable changes over unnecessary repository restructuring.",
    "Preserve the original work and attribution of all team members.",
    "Keep all academic deliverables and documentation in professional English.",
    "Complete all feasible remediation tasks and explicitly document external dependencies that prevent completion."
  ],
  "authoritative_sources": {
    "priority_order": [
      "Official DS675 course instructions and syllabus",
      "Official Milestone 4 assignment requirements and grading rubric",
      "Original Milestone 2 proposal",
      "Approved learning objective and methodology",
      "Original dataset and verified provenance records",
      "Frozen experimental configurations",
      "Original predictions and independently verified experimental outputs",
      "Member-authored experimental documentation",
      "Current report and repository documentation"
    ],
    "instruction": "If sources conflict, identify the conflict explicitly. Do not silently reconcile disagreements or assume that repository documentation overrides official course requirements."
  },
  "protected_scientific_protocol": {
    "learning_task": "One-day-ahead supervised regression for previously observed simulated nicotine-pouch users.",
    "target": "Overall_Craving_Score",
    "information_cutoff": "All predictors must be available by the end of day t when predicting day t+1.",
    "expected_dataset": {
      "rows": 30000,
      "columns": 35,
      "participants": 1000,
      "days_per_participant": 30,
      "observed_targets": 29651,
      "missing_targets": 349,
      "nature": "Simulated participant-day panel"
    },
    "chronological_splits": {
      "initial_history": "Day 1",
      "inner_fold_1": {
        "fit": "Days 2-10",
        "validation": "Days 11-13",
        "expected_scored_rows": 2964
      },
      "inner_fold_2": {
        "fit": "Days 2-13",
        "validation": "Days 14-16",
        "expected_scored_rows": 2960
      },
      "inner_fold_3": {
        "fit": "Days 2-16",
        "validation": "Days 17-20",
        "expected_scored_rows": 3964
      },
      "inner_validation_total": 9888,
      "outer_validation": {
        "days": "21-25",
        "expected_scored_rows": 4932
      },
      "final_refit": {
        "days": "2-25",
        "expected_observed_rows": 23721
      },
      "held_out_test": {
        "days": "26-30",
        "expected_forecasts_per_method": 5000,
        "expected_scored_rows_per_method": 4930
      }
    },
    "feature_sets": {
      "reference": 23,
      "add_psychology": 28,
      "add_habits": 29,
      "add_both": 34,
      "adapted_kaggle_ridge": 49
    },
    "primary_models": [
      "Ridge Regression",
      "Random Forest",
      "XGBoost"
    ],
    "statistical_baselines": [
      "Training mean",
      "Persistence",
      "Participant historical median"
    ],
    "primary_metric": "MAE",
    "secondary_metrics": [
      "RMSE",
      "R-squared"
    ],
    "uncertainty_estimation": {
      "method": "Paired participant-level percentile bootstrap",
      "replicates": 2000,
      "seed": 42,
      "confidence_level": 0.95,
      "weighting": "Equal weight per scored participant-day",
      "contrast_definition": "MAE_reference - MAE_variant"
    },
    "instruction": "Verify these values against the authoritative experimental records. Investigate any discrepancies without changing the scientific protocol simply to satisfy expected values."
  },
  "execution_phases": [
    {
      "phase": 0,
      "name": "Repository inspection and preservation",
      "priority": "critical",
      "tasks": [
        "Inspect the repository tree, current branch, Git HEAD, remotes, worktree status and relevant commit history.",
        "Determine whether the previously observed repository reference is a commit SHA, tree SHA or another Git object.",
        "Identify all existing uncommitted changes and preserve them.",
        "Inspect repository-specific instructions, including AGENTS.md, CONTRIBUTING.md and existing documentation conventions.",
        "Read the official rubric, syllabus, original proposal, methodology and contribution records.",
        "Compare the current repository state with every finding from the previous audit.",
        "Classify findings as confirmed, already resolved, not applicable, unsupported or requiring external input.",
        "Establish a baseline inventory of report files, experimental outputs, source files, dependencies and submission artifacts.",
        "Record the initial report page count, file hash and relevant Git identifiers.",
        "Do not overwrite or delete original experimental evidence."
      ],
      "acceptance_criteria": [
        "The actual starting repository state is documented.",
        "Existing user changes are preserved.",
        "Every remediation task is grounded in verified evidence."
      ]
    },
    {
      "phase": 1,
      "name": "Official rubric and academic compliance audit",
      "priority": "critical",
      "tasks": [
        "Extract every explicit Milestone 4 requirement from the authoritative assignment instructions.",
        "Verify the grading criteria, point allocations and submission requirements.",
        "Create a requirement-to-evidence compliance matrix.",
        "Verify the required report length of 5-8 pages against the official instructions.",
        "Verify team identification, learning objective, original proposal link, code access and documented contributions.",
        "Verify the group video duration, participation requirements, accessibility requirements and required report link.",
        "Verify Week 14 Discussion Forum requirements and the official submission process.",
        "Review the course's academic integrity and AI-use policies where available.",
        "Distinguish mandatory requirements from recommended improvements.",
        "Identify any course instructions unavailable in the repository or local project files."
      ],
      "acceptance_criteria": [
        "Every official requirement has a documented status and supporting evidence.",
        "No requirement is marked complete without evidence.",
        "Missing external deliverables are clearly distinguished from repository deficiencies."
      ]
    },
    {
      "phase": 2,
      "name": "Scientific and statistical consistency audit",
      "priority": "critical",
      "tasks": [
        "Read the entire report and trace every material scientific claim to its supporting source.",
        "Verify the abstract, learning objective, data description, methodology, results, discussion and conclusions.",
        "Verify dataset dimensions, missingness, participant-day uniqueness and provenance claims.",
        "Verify chronological splitting, within-participant lag construction and rolling-window alignment.",
        "Verify that preprocessing is fitted exclusively on eligible fitting observations.",
        "Verify that missing outcomes are excluded from fitting and scoring without unnecessarily discarding valid historical measurements.",
        "Verify feature counts and feature-group definitions against actual implementation.",
        "Verify model selection, candidate counts, hyperparameter grids, selected settings and random seeds.",
        "Verify the distinction between chronological validation and final held-out evaluation.",
        "Verify that test-period observations are used only as sequentially available history and not for parameter updates or model selection.",
        "Cross-check every reported MAE, RMSE, R-squared, fitting score and bootstrap interval against its authoritative artifact.",
        "Verify reported relative improvements and absolute MAE differences using full-precision values.",
        "Check that rounding does not produce misleading statements, especially the maximum observed MAE reduction.",
        "Verify that every reported interval includes or excludes zero as claimed.",
        "Confirm that all methods are evaluated on identical scoring keys within each comparison.",
        "Confirm that Andres and Kate used the same held-out outcomes.",
        "Verify the claim concerning near-identical validation forecasts from Kate and Nahreg.",
        "Verify the pooled and participant-centered correlations reported in Figure 1.",
        "Verify the AI-assisted exploratory sweep, PCA findings, early-stopping comparison and individual Ridge pilot.",
        "Confirm that complementary experiments remained restricted to development data.",
        "Correct any unsupported or overstated scientific interpretation."
      ],
      "statistical_interpretation_constraints": [
        "Do not interpret confidence intervals containing zero as proof of equivalence.",
        "Do not claim that psychological measurements or habits have no predictive value universally.",
        "Limit conclusions to the observed synthetic dataset, forecast horizon, evaluated implementations and scoring period.",
        "Describe Andres and Kate as separate implementations evaluated on shared outcomes, not independent statistical replications.",
        "Distinguish pooled predictive performance from within-participant fluctuation prediction.",
        "Do not claim statistically significant superiority of the historical median over other methods unless supported by an appropriate analysis.",
        "Describe the historical median as the best observed method according to the reported metrics.",
        "Do not imply generalization to previously unseen participants.",
        "Do not imply clinical effectiveness or causal conclusions from simulated data."
      ],
      "acceptance_criteria": [
        "All material numerical and scientific claims are traceable.",
        "No identified data leakage remains unaddressed.",
        "The report accurately represents the strength and limitations of the evidence."
      ]
    },
    {
      "phase": 3,
      "name": "Benchmark attribution and external source verification",
      "priority": "high",
      "tasks": [
        "Verify the identity and provenance of DataSciKhan's Smoking Addiction Dataset, version 1.",
        "Verify the original Kaggle notebook by Rizki Surya Nugroho, including script version 351856888.",
        "Verify the separate author GitHub revision referenced by commit aa3faf5.",
        "Confirm the original Kaggle metrics and their location in the saved notebook.",
        "Verify claims concerning target-day predictors, original fitting periods and rolling windows crossing participant boundaries.",
        "Verify that the adapted benchmark preserves the documented predictor design and Ridge penalty where claimed.",
        "Clearly distinguish the original Kaggle prediction task from the cutoff-aligned forecasting task.",
        "Add a direct link to the original Kaggle dataset in the report bibliography or data section.",
        "Add a direct version-specific link to the original Kaggle notebook.",
        "Retain the verified dataset snapshot and independent GitHub revision links as supplementary evidence.",
        "Verify bibliography entries for Ridge, Random Forest, XGBoost and scikit-learn.",
        "Add missing DOI links only when they can be verified."
      ],
      "expected_external_resources": {
        "dataset": "https://www.kaggle.com/datasets/datascikhan/smoking-addiction-dataset",
        "original_notebook": "https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888"
      },
      "acceptance_criteria": [
        "Original sources are correctly attributed.",
        "Original and adapted benchmark results cannot be confused.",
        "External references are accessible or explicitly documented as access-restricted."
      ]
    },
    {
      "phase": 4,
      "name": "Experimental reproducibility and artifact completeness",
      "priority": "high",
      "tasks": [
        "Inspect the complete reproduction workflows for Andres, Kate and Nahreg.",
        "Verify dataset hashes, input fingerprints, manifests, frozen configurations and dependency specifications.",
        "Determine whether a clean repository clone contains everything required to reproduce the principal findings.",
        "Inspect the pinned Python and package versions.",
        "Run existing preparation tests and independent verification scripts where the environment permits.",
        "Perform reproduction in a clean or isolated environment using a new run identifier.",
        "Do not overwrite historical runs or original member-uploaded outputs.",
        "Reproduce the frozen Ridge evaluation, statistical baselines, metrics and bootstrap intervals.",
        "Compare reproduced outputs with original hashes and documented numerical tolerances.",
        "Verify forecast generation before joining target outcomes.",
        "Verify that all final predictions contain the expected participant-day keys and finite forecast values.",
        "Inspect whether the original final predictions from Andres remain available in local Git-ignored directories.",
        "Publish the original frozen prediction artifact only if its provenance and hash can be verified.",
        "If the original artifact is unavailable, regenerate it through the frozen workflow and clearly label it as reproduced.",
        "Store only the necessary final prediction artifacts, manifests and verification evidence in an appropriate tracked directory.",
        "Avoid publishing the entire temporary working directory.",
        "Verify applicable dataset redistribution permissions before adding new derived artifacts.",
        "Update all relevant reproduction instructions and artifact indexes.",
        "Provide portable reproduction instructions for Windows and Linux where practical."
      ],
      "andres_prediction_artifacts": {
        "expected_contents": [
          "Participant identifier",
          "Target day",
          "Forecast origin day",
          "Eight full-precision method predictions"
        ],
        "expected_rows": 5000,
        "required_metadata": [
          "Source revision",
          "Artifact origin",
          "SHA-256 fingerprint",
          "Generation command",
          "Environment versions",
          "Verification status"
        ]
      },
      "acceptance_criteria": [
        "Principal results can be reproduced without relying on undocumented local files, or all remaining dependencies are explicitly documented.",
        "Original and regenerated artifacts are clearly distinguished.",
        "Reproducibility claims are supported by actual execution evidence."
      ]
    },
    {
      "phase": 5,
      "name": "Kate implementation reproduction discrepancy investigation",
      "priority": "high",
      "tasks": [
        "Inspect Kate's training scripts, evaluation scripts, executed notebooks, frozen configuration, manifests and original results.",
        "Investigate the previously documented Random Forest and XGBoost reproduction differences.",
        "Compare available original and reproduced Python, NumPy, pandas, scikit-learn and XGBoost versions.",
        "Compare estimator configurations, random seeds, thread counts, CPU or GPU settings and preprocessing behavior.",
        "Verify candidate rankings and identify any change in the selected XGBoost configuration.",
        "Quantify the numerical differences between original and reproduced tree-model results.",
        "Identify the root cause only when supported by evidence.",
        "Do not assume that environmental differences explain discrepancies without verification.",
        "Verify whether Ridge remains the selected model family.",
        "Verify whether the final held-out Ridge and baseline results remain reproducible.",
        "Preserve Kate's original uploaded results.",
        "Create or update a dedicated reproduction discrepancy record.",
        "Update the report's reproduction disclosure if additional verified information becomes available."
      ],
      "required_discrepancy_record": [
        "Original environment if known",
        "Reproduction environment",
        "Original hyperparameters",
        "Reproduced hyperparameters",
        "Original metrics",
        "Reproduced metrics",
        "Absolute differences",
        "Verified or suspected causes",
        "Unresolved uncertainties",
        "Impact on scientific conclusions",
        "Recommended resolution"
      ],
      "acceptance_criteria": [
        "Reproduction discrepancies are transparent and quantified where possible.",
        "No historical results are silently replaced.",
        "The impact on final conclusions is explicitly evaluated."
      ]
    },
    {
      "phase": 6,
      "name": "Repository documentation synchronization",
      "priority": "high",
      "tasks": [
        "Update the root README to represent the complete integrated report.",
        "Include both Andres and Kate held-out evaluations in the main findings summary.",
        "Update the uncertainty summary from three to six paired intervals where supported by current evidence.",
        "Correct outdated report page counts, figure numbers, table numbers and section references.",
        "Update docs/evidence_review.md to reflect the current report and all three members' documented work.",
        "Preserve historical verification records and add new dated verification records instead of rewriting historical events.",
        "Update report/README.md to accurately describe the current report build and evidence structure.",
        "Update results/README.md, src/README.md and notebooks/README.md where necessary.",
        "Review docs/methodology.md, docs/work_plan.md, docs/decisions.md and docs/contributions.md for consistency.",
        "Verify that approved historical methodology is not retroactively rewritten to match later experimental decisions.",
        "Document legitimate implementation differences across Andres, Kate and Nahreg.",
        "Remove or clearly label stale drafts that could be mistaken for current authoritative results.",
        "Create a clear navigation path from the repository homepage to the report, code, data, results and reproduction instructions."
      ],
      "acceptance_criteria": [
        "The README, report and evidence documentation describe the same project state.",
        "Every numerical claim in the updated documentation matches its authoritative source.",
        "Historical records remain distinguishable from current documentation."
      ]
    },
    {
      "phase": 7,
      "name": "Member contributions and research integrity",
      "priority": "high",
      "tasks": [
        "Cross-check member contributions against commit history, notebooks, authored documentation and available team records.",
        "Verify Kate's original proposal, dataset review, experimental implementation, held-out evaluation and written experimental summary.",
        "Verify Nahreg's development experiments, uncertainty analysis, learning objective review and any documented writing or report-review activities.",
        "Verify Andres's dataset audit, methodology, preparation, experiments, verification, exploratory sweep and report integration.",
        "Identify contributions that are not currently supported by repository evidence.",
        "Document writing, interpretation, review and presentation contributions only when they actually occurred.",
        "Do not invent a writing contribution for Nahreg or any other team member.",
        "Do not artificially equalize the documented distribution of work.",
        "Where evidence is missing, identify the specific information requiring member confirmation.",
        "Ensure that the PDF contribution section and docs/contributions.md remain consistent.",
        "Review AI-assisted implementation, experimentation, verification, figure generation and drafting disclosures.",
        "Verify that AI disclosure accurately distinguishes student responsibilities from AI assistance.",
        "Identify any unresolved academic policy questions requiring instructor or team confirmation."
      ],
      "acceptance_criteria": [
        "Every material contribution is supported by evidence or clearly identified as requiring confirmation.",
        "AI attribution is transparent and consistent.",
        "No contribution, approval or participation is fabricated."
      ]
    },
    {
      "phase": 8,
      "name": "Report editing, LaTeX quality and presentation",
      "priority": "high",
      "tasks": [
        "Edit the existing report source rather than introducing a competing report.",
        "Preserve the central research question and approved scientific structure.",
        "Improve clarity, concision and consistency of technical terminology.",
        "Improve the readability of the dense hyperparameter table without removing necessary methodological information.",
        "Improve the readability of the paired MAE contrast table.",
        "Consider reporting very small MAE differences using a clearly labeled scaled unit such as 10^-3 craving-score points.",
        "Preserve sufficient precision to communicate the magnitude of the observed differences.",
        "Verify figure axes, units, captions, legends and cross-references.",
        "Make the distinction between held-out results and exploratory development results unmistakable.",
        "Clarify that the two empirical implementations share the same test outcomes.",
        "Improve the interpretation of the pooled versus participant-centered correlation diagnostic.",
        "Review the discussion of PCA, feature selection, overfitting and historical baselines.",
        "Clarify reproduction limitations without overstating their impact.",
        "Add direct links to the original Kaggle resources.",
        "Add links to the evidence review and reproduction guide where space permits.",
        "Preserve useful commit-pinned hyperlinks.",
        "Maintain a professional scientific writing style.",
        "Avoid unnecessary promotional language, unsupported claims and repetitive explanations.",
        "Keep the final PDF within the officially required page limit.",
        "Use the available space efficiently without excessively reducing fonts or margins.",
        "Compile the complete LaTeX document and inspect the final PDF page by page."
      ],
      "quality_checks": [
        "No undefined references",
        "No unresolved citations",
        "No missing figures or tables",
        "No material text clipping",
        "No illegible tables",
        "No unexplained LaTeX warnings",
        "Correct numbering and cross-references",
        "Consistent decimal precision",
        "Accessible hyperlinks",
        "Required page count"
      ],
      "acceptance_criteria": [
        "The report is scientifically accurate, readable and complete.",
        "All tables and figures are internally consistent.",
        "The compiled PDF satisfies the official formatting requirements."
      ]
    },
    {
      "phase": 9,
      "name": "Automated report assets and numerical regression checks",
      "priority": "medium",
      "tasks": [
        "Inspect src/build_milestone4_assets.py and the existing generated figures and tables.",
        "Determine which report tables are generated automatically and which are manually transcribed.",
        "Automate the side-by-side held-out metrics table using the authoritative Andres and Kate result files where practical.",
        "Automate the paired contrast table using the original bootstrap output files.",
        "Consider automating development comparison tables if reliable structured sources already exist.",
        "Avoid unnecessary automation that would increase complexity without improving reliability.",
        "Add checks for expected method identifiers, row counts, scoring cohorts and metric availability.",
        "Add checks for deterministic rounding and table formatting.",
        "Preserve the source attribution for every generated asset.",
        "Verify that regeneration does not alter the underlying experimental values.",
        "Add or update regression tests for numerical consistency between structured evidence and report assets.",
        "Regenerate the figures and tables and compare them with their expected sources."
      ],
      "acceptance_criteria": [
        "Key report tables are generated from authoritative structured artifacts or independently validated.",
        "Changes in source metrics cannot silently produce inconsistent report values.",
        "The report build remains straightforward and maintainable."
      ]
    },
    {
      "phase": 10,
      "name": "Comprehensive hyperlink and navigation audit",
      "priority": "high",
      "tasks": [
        "Extract all external hyperlinks and internal destinations from the newly compiled PDF.",
        "Count total hyperlink annotations and unique destinations.",
        "Verify repository URLs, file paths, commit references, Markdown anchors and PDF internal destinations.",
        "Verify that commit-pinned links reference existing Git objects and paths.",
        "Verify all links to the original proposal, dataset, code, notebooks, metrics and reproduction evidence.",
        "Verify external bibliography URLs.",
        "Audit relative Markdown links across key repository documentation.",
        "Verify that linked paths use correct capitalization and URL encoding.",
        "Check that GitHub links remain accessible to the intended instructor audience.",
        "Where practical, distinguish anonymous public accessibility from authenticated repository access.",
        "Distinguish confirmed broken links from network failures, rate limits, authentication restrictions and inconclusive checks.",
        "Replace broken destinations with verified authoritative alternatives.",
        "Avoid replacing stable commit-pinned evidence links with mutable branch links unnecessarily.",
        "Generate a machine-readable hyperlink audit report."
      ],
      "acceptance_criteria": [
        "No confirmed broken links remain in the final report.",
        "Unverifiable links are explicitly documented.",
        "The report provides a reliable navigation path to its supporting evidence."
      ]
    },
    {
      "phase": 11,
      "name": "Group video and submission deliverables",
      "priority": "critical",
      "tasks": [
        "Inspect presentation/README.md and any existing presentation materials.",
        "Verify whether a genuine completed group video and shareable URL already exist.",
        "If a valid video URL exists, verify accessibility and incorporate it into the report and repository documentation.",
        "If the video does not exist, do not invent a URL or mark the requirement as completed.",
        "Prepare a concise group presentation plan consistent with the required 5-10 minute duration.",
        "Prepare a coordinated speaker allocation for all three members, subject to their agreement.",
        "Prepare speaker notes grounded in each member's documented contributions.",
        "Prioritize the learning objective, chronological methodology, leakage prevention, benchmark adaptation, principal findings and limitations.",
        "Use the existing scientific figures and verified metrics instead of introducing unsupported presentation claims.",
        "Prepare a draft Week 14 Discussion Forum post in accordance with the official instructions.",
        "Prepare a final submission checklist.",
        "Identify every external action requiring actual team participation or user confirmation.",
        "Do not claim that the video has been recorded, uploaded or submitted unless independently verified."
      ],
      "suggested_video_duration_minutes": 7,
      "suggested_video_structure": [
        {
          "segment": "Research question and dataset",
          "duration_seconds": 60
        },
        {
          "segment": "Forecasting methodology and leakage prevention",
          "duration_seconds": 90
        },
        {
          "segment": "Model selection and adapted Kaggle benchmark",
          "duration_seconds": 75
        },
        {
          "segment": "Held-out results and uncertainty",
          "duration_seconds": 90
        },
        {
          "segment": "Complementary experiments",
          "duration_seconds": 60
        },
        {
          "segment": "Interpretation, limitations and contributions",
          "duration_seconds": 45
        }
      ],
      "acceptance_criteria": [
        "All preparatory presentation materials are complete.",
        "The report includes the genuine video link if available.",
        "Any missing recording, upload or Canvas submission remains explicitly pending.",
        "The project is not falsely declared fully submitted."
      ]
    },
    {
      "phase": 12,
      "name": "Independent final verification and release readiness",
      "priority": "critical",
      "tasks": [
        "Perform a final review from the perspective of an instructor unfamiliar with the repository.",
        "Perform a final review from the perspective of an independent researcher attempting reproduction.",
        "Re-run feasible tests and verification scripts after all modifications.",
        "Verify that scientific results and original evidence were not unintentionally modified.",
        "Verify that no final test data influenced model selection.",
        "Verify that all regenerated tables match their source artifacts.",
        "Verify that the report compiles successfully.",
        "Inspect the final PDF visually on every page.",
        "Verify the final PDF page count and file fingerprint.",
        "Verify that the tracked report/main.pdf matches the final compiled report.",
        "Verify repository navigation and all critical hyperlinks.",
        "Review the complete Git diff for unintended changes.",
        "Check that no credentials, secrets, temporary environments or unnecessary generated files are included.",
        "Review the official rubric again and assign evidence-supported compliance statuses.",
        "Prepare a consolidated release description and proposed release tag.",
        "Report all unresolved blockers and external submission dependencies."
      ],
      "proposed_release_tag": "milestone-4-final",
      "acceptance_criteria": [
        "All feasible critical and high-priority remediation tasks have been completed or explicitly justified as blocked.",
        "The report and repository are synchronized.",
        "The final scientific findings remain faithful to the original verified evidence.",
        "The project has a clear, reproducible submission candidate."
      ]
    }
  ],
  "expected_numeric_regression_checks": {
    "instruction": "Use these previously observed values as regression checkpoints. Confirm them against the original full-precision experimental records rather than treating rounded values as authoritative source data.",
    "andres_test_mae": {
      "reference": 0.531967,
      "add_psychology": 0.531773,
      "add_habits": 0.532124,
      "add_both": 0.531743,
      "kaggle_ridge": 0.524710,
      "training_mean": 1.359607,
      "persistence": 0.699290,
      "historical_median": 0.508347
    },
    "kate_test_mae": {
      "reference": 0.531907,
      "add_psychology": 0.531679,
      "add_habits": 0.531925,
      "add_both": 0.531509,
      "kaggle_ridge": 0.524142,
      "training_mean": 1.359607,
      "persistence": 0.699290,
      "historical_median": 0.508347
    },
    "development_diagnostics": {
      "pooled_adjacent_day_correlation": 0.859,
      "participant_centered_correlation": -0.054,
      "observed_adjacent_day_pairs": 18600,
      "historical_median_validation_mae": 0.502332,
      "exploratory_configurations": 208,
      "ridge_nine_craving_inputs_validation_mae": 0.519596,
      "ridge_pca_validation_mae": 0.552949,
      "individual_model_pilot": {
        "participants": 5,
        "scored_rows": 25,
        "shared_ridge_mae": 0.5722,
        "individual_ridge_mae": 0.9163,
        "historical_median_mae": 0.5160,
        "participants_improved": 1
      }
    },
    "expected_primary_conclusions": [
      "Ridge was the selected learned model family in the two final evaluation implementations.",
      "Adding psychological measurements or habits produced very small and inconsistent changes in held-out MAE.",
      "All six reported pointwise paired bootstrap intervals include zero.",
      "The adapted Kaggle Ridge achieved the lowest observed MAE among fitted models.",
      "The historical median achieved the lowest observed held-out MAE overall.",
      "The findings are conditional on the simulated dataset, observed participants, five test days and evaluated forecasting protocol."
    ]
  },
  "scope_control": {
    "permitted": [
      "Correct documentation errors",
      "Improve report clarity and structure",
      "Repair verified broken links",
      "Improve attribution",
      "Regenerate existing scientific figures and tables",
      "Add reproducibility evidence",
      "Run previously specified experiments for reproduction",
      "Add validation and regression tests",
      "Publish verified or clearly labeled reproduced prediction artifacts locally",
      "Improve repository navigation",
      "Prepare presentation and submission materials",
      "Prepare release metadata"
    ],
    "prohibited": [
      "Selecting new models using held-out outcomes",
      "Changing the approved research question without justification and authorization",
      "Changing the chronological split to improve results",
      "Optimizing the historical median after inspecting held-out performance",
      "Introducing neural networks or additional model families without a specific scientific need",
      "Replacing original experiment files with different reproduced results",
      "Manufacturing missing member contributions",
      "Fabricating successful verification outcomes",
      "Inventing video URLs or Canvas submission confirmations",
      "Removing attribution to original external work",
      "Suppressing unfavorable experimental findings",
      "Force-pushing, rewriting Git history or deleting member work",
      "Publishing remote releases, pushing commits or changing repository visibility without authorization"
    ]
  },
  "course_content_alignment": {
    "instruction": "Verify that the report and repository demonstrate relevant DS675 course concepts without claiming that all course topics were implemented or that every topic is required.",
    "concepts_to_review": [
      "Supervised regression",
      "Linear models",
      "Regularization",
      "Feature engineering",
      "Feature selection",
      "Cross-validation",
      "Hyperparameter optimization",
      "Decision trees",
      "Random Forest",
      "Gradient boosting",
      "Principal Component Analysis",
      "Model performance evaluation",
      "Overfitting and generalization"
    ],
    "expected_action": "Update the existing course crosswalk if necessary, using verified lecture references and actual experimental evidence."
  },
  "deliverables": {
    "required_updated_artifacts": [
      "report/main.tex",
      "report/main.pdf",
      "Relevant report section files",
      "report/references.bib",
      "README.md",
      "docs/evidence_review.md",
      "docs/contributions.md",
      "report/README.md",
      "presentation/README.md"
    ],
    "conditional_updated_artifacts": [
      "docs/methodology.md",
      "docs/work_plan.md",
      "docs/decisions.md",
      "results/README.md",
      "src/README.md",
      "notebooks/README.md",
      "src/build_milestone4_assets.py",
      "Generated LaTeX tables",
      "Generated scientific figures",
      "Verified final prediction artifacts",
      "Dependency specifications",
      "Reproduction scripts",
      "Numerical regression tests"
    ],
    "proposed_new_artifacts": [
      {
        "path": "docs/final_submission_audit.md",
        "purpose": "Consolidated audit findings, remediation status, evidence and rubric compliance."
      },
      {
        "path": "docs/submission_checklist.md",
        "purpose": "Mandatory deliverables, completed actions and external dependencies."
      },
      {
        "path": "docs/reproducibility_review.md",
        "purpose": "Independent reproduction results and documented implementation discrepancies."
      },
      {
        "path": "presentation/speaker_notes.md",
        "purpose": "Evidence-based group presentation script and suggested speaker allocation."
      },
      {
        "path": "presentation/discussion_forum_draft.md",
        "purpose": "Draft Week 14 Discussion Forum submission."
      },
      {
        "path": "results/verification/link_audit.json",
        "purpose": "Machine-readable report and repository hyperlink verification."
      },
      {
        "path": "results/verification/final_verification.json",
        "purpose": "Machine-readable final scientific and technical verification."
      }
    ],
    "artifact_instruction": "Adapt proposed file paths to the existing repository conventions when equivalent files already exist. Avoid duplicate documents, redundant directories and unnecessary maintenance burden."
  },
  "git_strategy": {
    "preserve_existing_work": true,
    "recommended_branch": "milestone4/final-quality-assurance",
    "commit_strategy": "Use coherent, reviewable changes grouped by remediation purpose.",
    "remote_push": false,
    "force_push": false,
    "history_rewrite": false,
    "remote_release_creation": false,
    "tag_creation_policy": "Prepare the proposed tag and release description. Create or publish the final release only after the required deliverables are complete and the user authorizes the action.",
    "instruction": "Follow existing repository conventions. Do not create commits, branches or tags that interfere with existing user work. Clearly report any Git operations performed."
  },
  "verification_status_schema": {
    "allowed_statuses": [
      "PASS",
      "FAIL",
      "PARTIAL",
      "BLOCKED",
      "NOT_APPLICABLE",
      "NOT_VERIFIED"
    ],
    "required_fields_per_check": [
      "check_id",
      "requirement",
      "status",
      "severity",
      "source_evidence",
      "verification_method",
      "expected_result",
      "actual_result",
      "remediation_performed",
      "remaining_action"
    ],
    "severity_levels": [
      "CRITICAL",
      "HIGH",
      "MEDIUM",
      "LOW",
      "INFORMATIONAL"
    ],
    "instruction": "A check must not receive PASS unless its acceptance criteria were actually verified."
  },
  "definition_of_done": [
    "The official rubric has been independently reviewed.",
    "All previous audit findings have a documented resolution status.",
    "The scientific protocol remains intact.",
    "All verified numerical results agree with authoritative evidence.",
    "Data leakage protections remain effective.",
    "The original and adapted Kaggle benchmarks are correctly distinguished and attributed.",
    "The final report contains the required number of pages.",
    "The final PDF compiles and passes visual inspection.",
    "All critical hyperlinks are verified or transparently documented as blocked.",
    "The root README and evidence review reflect the integrated report.",
    "The contributions of all members are accurately documented.",
    "AI assistance is transparently disclosed.",
    "Reproducibility limitations are documented.",
    "The principal experimental artifacts are available or reproducible through documented commands.",
    "The final tracked PDF matches the final compiled PDF.",
    "Presentation materials and discussion forum draft are prepared.",
    "The actual video link is included if available.",
    "Missing external deliverables are explicitly identified.",
    "No original member work or experimental evidence has been lost.",
    "The final repository revision is ready for human review and authorized submission."
  ],
  "final_response_requirements": {
    "format": "Structured Markdown technical completion report",
    "required_sections": [
      "Executive summary",
      "Initial repository state",
      "Authoritative requirements reviewed",
      "Previous findings and resolution matrix",
      "Scientific and statistical verification",
      "Reproducibility results",
      "Report and hyperlink verification",
      "Repository completeness",
      "Member contributions and AI disclosure",
      "Rubric compliance matrix",
      "Files created",
      "Files modified",
      "Tests and commands executed",
      "Git operations performed",
      "Unresolved issues and blockers",
      "Required human actions",
      "Final submission readiness assessment"
    ],
    "rubric_assessment": {
      "instruction": "Confirm the official point allocations before scoring. Provide an evidence-supported estimated score or range, not an official grade. Separate scientific readiness from complete submission readiness.",
      "previously_reported_categories": {
        "Objectives": 3,
        "Methodology": 5,
        "Contributions and Originality": 4,
        "Presentation": 3
      }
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
      "Any verification that could not be executed",
      "Any missing original artifact",
      "Any unresolved numerical discrepancy",
      "Any unavailable authoritative course instruction",
      "Any decision made without explicit user guidance",
      "Any unresolved attribution question",
      "Any external action still requiring team participation",
      "Any remaining risk to reproducibility or grading"
    ]
  },
  "final_execution_instruction": "Execute this remediation plan rather than merely describing it. Begin with repository inspection and verification of the previous findings. Implement all evidence-supported, non-destructive corrections that are feasible in the available environment. Work through the phases in dependency order, independently verify the resulting artifacts, and produce the final completion report. Do not stop at recommendations when a verified correction can be implemented. Do not declare full submission readiness while mandatory deliverables remain missing. Preserve scientific integrity, original experimental evidence, team attribution and the approved held-out evaluation protocol throughout the entire process."
}
~~~
