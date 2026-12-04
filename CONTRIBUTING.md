# Working together

**Agree on a task → work on it → share it → teammate review → integrate.**

1. **Agree on a small task.** Use team discussion, the [work plan](docs/work_plan.md), or an optional GitHub Issue (a task card). Agree who will do it, who can review it, and what would make it complete.
2. **Work on `main`.** In GitHub Desktop, select `main` and fetch the latest changes from `origin` before editing. Pull any incoming commits. Coordinate ownership when two people need to edit the same file.
3. **Share the change for review.** Explain what changed, what you checked, and what feedback you need. Share the diff or a readable draft with a teammate for substantive changes to code, analysis, the protocol, or the report.
4. **Integrate on `main`.** Address the review, check the diff again, and commit the agreed changes with a descriptive message. Check for new commits before pushing to `origin/main`. After the push, confirm that GitHub shows the expected revision.

GitHub Desktop provides the diff, commit, and synchronization controls for this workflow.

## Where to work

| Location | Use |
| --- | --- |
| [work/kate/](work/kate/), [work/nahreg/](work/nahreg/), [work/andres/](work/andres/) | Individual exploration; these folders do not assign responsibilities |
| [src/](src/README.md) | Reviewed reusable preparation, modeling, and evaluation code |
| [notebooks/](notebooks/README.md) | Integrated analyses using shared code |
| [results/](results/README.md) | Recorded experiments and shared comparison outputs |
| [report/](report/README.md) | Official report writing in separate LaTeX section files |

Coordinate one editor at a time for each notebook or report section. Use the [shared development tables](data/processed/next_day/development/) and the preparation and evaluation rules in the [approved methodology](docs/methodology.md). Record the data manifest for each run. Inspect changed files before sharing so credentials, large temporary outputs, and local data stay out of Git.

Use the [work plan](docs/work_plan.md) for the execution order, the [decision log](docs/decisions.md) for consequential agreements, and the [contribution record](docs/contributions.md) for completed work with evidence. Attribute external methods and adapted code where used, including source, version, and license conditions.
