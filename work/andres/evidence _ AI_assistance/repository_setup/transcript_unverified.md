# Set up DS675 project structure

Editorial note for Milestone 4. The transcript and two accompanying prompt excerpts mark references to the retired experiment template in brackets. The transcript’s repository links point to the corresponding setup revisions. The unedited records are preserved in the [pinned setup archive](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/tree/86dca3e6700ee6dff5600038baf5badd8d2a202b/work/andres/evidence%20_%20AI_assistance/Repository%20setup).

> User context
>
> Attachments:
> - Set up a simple, beginner-friendly repository structure for our DS675 Milestone…: `C:/Users/Andres/.codex/attachments/d6bd4194-66cc-4f7c-99dc-9183a243adf1/Pasted text.txt`

<details><summary>13 previous messages</summary>

> Voy a leer la solicitud adjunta y revisar el repositorio correspondiente para preparar la estructura.
>
> La carpeta contiene el PDF original de Milestone 2 y `.gitattributes`. Voy a conservar ambos y marcar las propuestas metodológicas como pendientes de acuerdo. Usaré la habilidad de PDF para revisar la propuesta y comprobar la plantilla LaTeX si las herramientas disponibles lo permiten.
>
> In this laptop I have Github desktop intalled and linked to the target repository. you could use this.
>
> <details><summary>Searched the web</summary>
>
> Searched the web for `https://www.kaggle.com/datasets/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset/data`
>
> </details>
>
> Sí, puedo aprovechar la instalación de GitHub Desktop. Buscaré el Git que incluye para revisar la rama y el remoto; no haré commits ni cambios remotos. La propuesta ya está leída: sus modelos y particiones quedarán documentados como antecedentes que el equipo debe revisar.
>
> Confirmé que el remoto coincide, la rama actual es `main` y no hay cambios locales pendientes. Git está disponible a través de GitHub Desktop, y también hay un compilador LaTeX instalado.
>
> Crearé la estructura y las guías en inglés, con responsables y decisiones pendientes. La plantilla distinguirá entre evaluar participantes nuevos y predecir días futuros de participantes conocidos, porque esos escenarios requieren particiones diferentes.
>
> <details><summary>Created 22 files</summary>
>
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/.gitignore` (+80 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/CONTRIBUTING.md` (+30 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/README.md` (+56 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/data/README.md` (+34 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/data/processed/.gitkeep` (+1 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/data/raw/.gitkeep` (+1 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/contributions.md` (+15 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/decisions.md` (+15 -0)
> - Wrote `[retired experiment template path]` (+33 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/methodology.md` (+91 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/work_plan.md` (+14 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/notebooks/README.md` (+5 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/presentation/README.md` (+9 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/results/README.md` (+13 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/results/experiments/.gitkeep` (+1 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/results/figures/.gitkeep` (+1 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/results/tables/.gitkeep` (+1 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/src/README.md` (+5 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/work/README.md` (+5 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/work/andres/.gitkeep` (+1 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/work/kate/.gitkeep` (+1 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/work/nahreg/.gitkeep` (+1 -0)
>
> </details>
>
> La estructura de colaboración y planificación ya está creada. Incluye el registro de contribuciones sin trabajo inventado, una plantilla por experimento y reglas para mantener los datos originales y los archivos temporales fuera de Git. Ahora prepararé y compilaré el informe de borrador para comprobar sus referencias y presentación.
>
> <details><summary>Created 9 files, edited 3 files</summary>
>
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/README.md` (+43 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/main.tex` (+41 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/references.bib` (+21 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/01_introduction.tex` (+14 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/02_data.tex` (+12 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/03_methodology.tex` (+26 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/04_results.tex` (+11 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/05_discussion.tex` (+12 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/06_conclusions_contributions.tex` (+29 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/03_methodology.tex` (+2 -2)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/main.tex` (+3 -0)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/references.bib` (+2 -0)
>
> </details>
>
> La plantilla compila en tres páginas, con bibliografía y las seis secciones solicitadas. La última compilación no muestra advertencias ni desbordamientos. Sigue siendo un borrador breve; el informe final deberá tener 5–8 páginas de contenido completo.
>
> Estoy revisando visualmente el PDF y comprobando los enlaces locales, las reglas de exclusión y que el PDF original permanezca intacto.
>
> <details><summary>Edited a file</summary>
>
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/CONTRIBUTING.md` (+2 -2)
>
> </details>
>
> this chat, should be in english. to do easy follow interaction betwen human and AI and after attach this chat as authorship evidence
>
> Understood. I’ll use English for the rest of this chat. The repository documentation is already in English, and my completion summary will clearly identify what I created and verified so the chat can serve as evidence of AI assistance.
</details>

Completed locally: **31 new files**, all documentation in English. Start with [README.md](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/dd8abd83736990fc41375903bb5ee819b5420633/README.md).

Created the collaboration guide, `.gitignore`, five planning/traceability documents, directory guides and placeholders, and the LaTeX report with six sections and bibliography.

Verified:

- Correct remote and `main` branch.
- Original proposal and `.gitattributes` unchanged.
- 31 local Markdown links, seven LaTeX file references, and 20 ignore-rule cases.
- Added-file diffs and whitespace checks.
- Successful compilation and visual inspection of all three template pages, with no final LaTeX warnings.

The compiled PDF is a **draft preview**, not the required 5–8 page final report.

:codex-file-citation{path="D:\GitHub\ML NJIT\MiniProject\DS675 - Smoking Addiction Dataset\report\main.pdf" purpose="output"}

No software installation was needed; I used GitHub Desktop’s bundled Git and the existing MiKTeX installation.

Team agreement is still needed on the prediction scenario, dataset version, feature groups, split, models, tuning, metrics, responsibilities, and deadlines.

For authorship evidence, this chat documents AI assistance in creating and checking the initial repository structure and documentation. No data was downloaded, models trained, commits made, or remote changes performed. The additions remain available for review in GitHub Desktop.

> User context
>
> Attachments:
> - Review and improve our existing DS675 Milestone 4 repository. The main goal is …: `C:/Users/Andres/.codex/attachments/92dc4d7c-4cde-4781-8926-e29009180ae9/Pasted text.txt`

<details><summary>8 previous messages</summary>

> I’ll read the attached request, then review the repository and its current changes before making improvements.
>
> The repository is clean on `main`, and its remote matches the requested project. I also found and read the original rubric.
>
> I’ll give teammates one practical next step in the work plan and give each document a distinct purpose. I’ll shorten the experiment record by linking shared information, retain the scientific safeguards, and move report-writing instructions out of the printed narrative.
>
> The methodology review also needs one clarification: correlation or same-day timing alone does not make a measurement leakage. Eligibility depends on how the target is constructed and what information is available at the prediction cutoff. I’ll make that explicit while retaining participant-aware and time-aware evaluation options.
>
> <details><summary>Edited 13 files</summary>
>
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/CONTRIBUTING.md` (+16 -22)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/README.md` (+15 -42)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/contributions.md` (+7 -11)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/decisions.md` (+7 -11)
> - Wrote `[retired experiment template path]` (+9 -30)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/work_plan.md` (+29 -10)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/methodology.md` (+33 -66)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/data/README.md` (+13 -16)
> - Wrote `[retired experiment template path]` (+1 -1)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/notebooks/README.md` (+2 -2)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/presentation/README.md` (+4 -4)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/results/README.md` (+5 -9)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/src/README.md` (+4 -2)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/work/README.md` (+1 -1)
>
> </details>
>
> The README now has separate routes for teammates and evaluators. The collaboration guide makes Issues optional, and the experiment record links to shared protocol, data, and environment information instead of repeating it. The work plan also has a compact mapping to all four rubric categories.
>
> I’m now revising the LaTeX draft so it prints short placeholders and academic context, with detailed writing guidance kept in comments and the report guide.
>
> <details><summary>Edited 9 files</summary>
>
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/README.md` (+17 -21)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/main.tex` (+5 -8)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/references.bib` (+3 -5)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/01_introduction.tex` (+4 -6)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/02_data.tex` (+7 -9)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/03_methodology.tex` (+16 -19)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/04_results.tex` (+5 -10)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/05_discussion.tex` (+8 -10)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/06_conclusions_contributions.tex` (+9 -14)
>
> </details>
>
> The revised draft compiles cleanly to two pages, and I’ve visually checked both pages. The link checks also pass: 52 local links, including six heading anchors, and all seven LaTeX file references.
>
> The folder structure is unchanged, the original proposal is intact, and no new tracked files were added. I’m finishing the diff review to check that the shorter documents retain the necessary scientific detail.
>
> <details><summary>Edited a file</summary>
>
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/methodology.md` (+1 -1)
>
> </details>
</details>

Improved the existing repository locally, keeping its folder structure.

- **Simpler navigation:** [README.md](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/7b689f0159acadd2c866c4202616114eb433f3b3/README.md) now gives teammates a next step and evaluators direct routes to evidence.
- **Lighter collaboration:** Issues are optional; substantive shared changes retain teammate review. Experiment records link shared settings instead of repeating them.
- **Cleaner report:** drafting guidance moved into comments, compilation instructions appear only in the report guide, and bibliography entries contain source information.

Changed **22 existing files**: README, CONTRIBUTING, all five planning documents, seven folder guides, and the LaTeX source/bibliography. No new tracked files were added.

Preserved training-only preprocessing, participant/temporal separation, held-out testing, justified models and tuning, identical evaluation observations, Kaggle comparison, attribution, synthetic-data limitations, and member-contribution requirements. Feature eligibility now explicitly depends on target construction and prediction-time availability.

Checks passed: **52 local links**, including six heading anchors; seven LaTeX references; whitespace/diff review; unchanged proposal hash; and clean compilation with visual inspection of both pages.

Revised draft preview—two pages, not the final report:

:codex-file-citation{path="D:\GitHub\ML NJIT\MiniProject\DS675 - Smoking Addiction Dataset\report\main.pdf" purpose="output"}

The team still needs to agree on the prediction scenario, dataset/features, evaluation protocol, model/metric choices, and assignments. Scientific execution and reproducibility remain unvalidated. No commits or remote changes were made.

> ```sql
> Improve the existing repository with a small, focused usability pass:
>
> https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset
>
> Local clone:
> D:\GitHub\ML NJIT\MiniProject\DS675 - Smoking Addiction Dataset
>
> Inspect current files, applicable AGENTS.md instructions, and local
> changes first. Preserve the existing structure and scientific content.
>
> Make three improvements:
>
> 1. In docs/work_plan.md, replace general coordination prose with a
> small “Current tasks” table: task, owner, status, and next action.
> Include only the immediate steps already supported by the plan.
> Leave owners unassigned unless an actual agreement is documented.
> Do not create another tracking document.
>
> 2. Make [retired experiment template path] directly reusable under
> results/experiments/<experiment-id>/record.md without requiring
> manual link repairs. Keep shared information referenced rather
> than duplicated, and retain enough detail to reproduce each run.
>
> 3. In report/README.md, put a short writing workflow before the
> compilation instructions: choose a section, edit its text, and
> request teammate review. Explain that one teammate can compile
> and share the PDF; everyone need not install LaTeX to begin writing.
>
> Remove remaining repetition and obsolete setup commentary only
> where it improves clarity. Use concise, natural English.
>
> Preserve rubric requirements: a precise supervised task, justified
> methods, fair Kaggle comparisons, attribution, meaningful coding,
> writing and presentation contributions from every member, one
> 5–8 page report, and one 5–10 minute video.
>
> Do not invent agreements, assignments, results, or completed work.
> Do not add folders, tools, automation, or new mandatory procedures.
>
> Check affected links and review the diff. Make local edits only:
> do not commit, push, train models, or change repository settings.
>
> Finish with a brief summary of changes and checks performed.
> ```

<details><summary>3 previous messages</summary>

> I’ll inspect the current files and local changes, then update the task table, experiment-template links, and report-writing workflow.
>
> The working tree is clean, and the remote matches. I’ll leave task owners unassigned and label the immediate tasks as proposed. For the experiment template, I’ll use repository links that work both in `docs/` and in a copied experiment record, while retaining exact commit/version requirements for reproducibility.
>
> <details><summary>Edited 3 files</summary>
>
> - Wrote `[retired experiment template path]` (+2 -2)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/work_plan.md` (+8 -5)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/README.md` (+10 -2)
>
> </details>
</details>

Updated three files:

- [work_plan.md](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/ee92598fa30cd88d6395f0336a64150a0b597ced/docs/work_plan.md): added a small **Current tasks** table with proposed steps and unassigned owners.
- [retired experiment template]: links now work unchanged when copied into an experiment folder; version and reproducibility details remain required.
- [report/README.md](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/ee92598fa30cd88d6395f0336a64150a0b597ced/report/README.md): added the writing workflow and clarified that one teammate can compile and share the PDF.

Passed 56 link/path checks, including the template’s intended location. Reviewed the diff and whitespace checks. Scientific content, rubric requirements, and folder structure remain unchanged. No commits or remote changes were made.

> ```yaml
> Update the repository to distinguish work already proposed by Kate
> Sazonova in Milestone 2 from decisions still requiring team agreement
> and experiments not yet performed.
>
> Repository:
> https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset
>
> Local clone:
> D:\GitHub\ML NJIT\MiniProject\DS675 - Smoking Addiction Dataset
>
> First read applicable AGENTS.md instructions, inspect local changes,
> and read the original Milestone 2 PDF. Preserve existing work.
>
> Make focused edits to README.md, docs/methodology.md,
> docs/work_plan.md, docs/contributions.md, and the LaTeX introduction
> where needed. Keep the current structure and avoid new documents.
>
> 1. Acknowledge the existing proposal
>
> Explain that Kate’s Milestone 2 proposal already includes:
> - Predicting Overall_Craving_Score.
> - Comparing psychological, lifestyle, and historical feature groups,
>   individually and in combination.
> - Ridge Regression, Random Forest, and XGBoost.
> - MAE, RMSE, and R-squared.
> - The proposed days 1–20 / 21–25 / 26–30 split.
> - Exploratory analysis, missing-value handling, scaling, and
>   historical feature engineering.
>
> Verify these statements against pages 13–14 and provide concise
> source references.
>
> 2. Clarify what remains open
>
> Replace language suggesting that the team must start from scratch
> with language about reviewing, confirming, and refining Kate’s plan.
>
> Keep these distinctions explicit:
> - Previously proposed by Kate.
> - Confirmed by the group only when documented.
> - Implemented or measured only when supported by evidence.
>
> Identify unresolved details: prediction cutoff and horizon, exact
> features, historical windows, tuning, and evaluation population.
>
> Flag the tension between keeping participants together on page 3
> and splitting their days across partitions on page 14. Do not
> resolve it without an agreed prediction scenario.
>
> Describe next-day prediction as a possible clarification, not as
> an established original contribution.
>
> 3. Preserve correct attribution
>
> Explain that numerical results summarized from Kaggle are external
> reported findings, not experiments performed by Kate or the group.
>
> Record Kate’s verified prior contribution in docs/contributions.md:
> the Milestone 2 document, dataset description, review of two Kaggle
> notebooks, and proposed experimental direction.
>
> Do not attribute implementation, reproduced results, group approval,
> or other members’ work without evidence.
>
> 4. Keep everything simple
>
> Use concise, natural English. Avoid repeating the same explanation
> across files. Preserve existing citations and use the existing
> proposal bibliography entry in LaTeX.
>
> Check affected links, references, and consistency. Review the diff.
>
> Make local edits only. Do not alter the original PDF, finalize
> scientific decisions, train models, commit, push, or publish.
>
> Finish with a brief summary of attribution corrections and the
> decisions that genuinely remain open.
> ```

<details><summary>4 previous messages</summary>

> I’ll read the proposal, check pages 13–14 and the splitting guidance on page 3, then update the five documents to distinguish Kate’s proposed work, documented group decisions, and measured results.
>
> Pages 13–14 confirm that Kate already proposed the target, feature-group comparisons, three models, metrics, chronological split, and preparation steps. Historical feature engineering draws on the example she reviewed on page 7; exact windows were not specified.
>
> The split guidance needs clarification: page 3 says to keep each participant’s observations together, while page 14 proposes splitting their days across partitions. I’ll flag that tension without choosing a scenario, and record Kate’s verified document/review contribution separately from implementation or reproduced results.
>
> <details><summary>Edited 5 files</summary>
>
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/README.md` (+3 -3)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/methodology.md` (+27 -11)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/contributions.md` (+1 -1)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/docs/work_plan.md` (+6 -6)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/01_introduction.tex` (+14 -7)
> - Wrote `./ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/report/sections/01_introduction.tex` (+6 -5)
>
> </details>
>
> The five documents now credit Kate’s existing plan and her verified Milestone 2 writing/review work. They distinguish the Kaggle authors’ reported results from group experiments, leave group confirmation tied to documented agreement, and flag the unresolved split tension.
>
> The revised introduction compiles cleanly with page-specific citations using the existing proposal entry. I’m checking the links, PDF layout, original-file hash, and final diff.
</details>

Updated the five requested files to:

- Credit Kate’s existing proposal and verified Milestone 2 writing/review contribution.
- Separate prior proposals, documented group agreement, and implemented/measured work.
- Identify Kaggle results as external reported findings.
- Flag the page 3 versus page 14 split tension without resolving it.

Still open: prediction cutoff and horizon, evaluation population and compatible split, exact features, historical windows, tuning, and group confirmation of the proposed plan.

Checks passed: 62 link/path checks, seven heading anchors, six PDF page references, bibliography citations, and diff/whitespace review. The original PDF is unchanged. The revised draft compiles without warnings and both pages were visually inspected.

Source checked, including pp. 3, 7, and 13–14:

:codex-file-citation{path="D:\GitHub\ML NJIT\MiniProject\DS675 - Smoking Addiction Dataset\Smoking Addiction Dataset Sazonova_Milestone 2.pdf" purpose="source"}

Recompiled draft preview—not the final report:

:codex-file-citation{path="D:\GitHub\ML NJIT\MiniProject\DS675 - Smoking Addiction Dataset\report\main.pdf" purpose="output"}

No scientific decisions were finalized, models trained, commits made, or remote changes performed.
