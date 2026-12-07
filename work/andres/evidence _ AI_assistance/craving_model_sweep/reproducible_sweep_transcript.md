# Sweep craving prediction models

**Dates (New York)** 2026-12-03.  
**Original session** [Open in Codex](codex://threads/01a23ef3-4162-7d50-b5b4-ed8a97bd5bb7) · `01a23ef3-4162-7d50-b5b4-ed8a97bd5bb7`.  
**Recovery source** Codex rollout `sessions/2026/12/03/rollout-2026-12-03T21-47-39-01a23ef3-4162-7d50-b5b4-ed8a97bd5bb7.jsonl`.

**Available dialogue** 1 user messages, 8 assistant updates, and 1 assistant responses.
**Publication review** Marked redactions cover local profile path (1).

[Archived share](https://chatgpt.com/s/cx_6b12307f49488191a0da17bc724fca39) (local sweep execution thread, with identity of hosted snapshot unresolved).

### Message 001

**Andres (user)** · source event `13`.

Run a reproducible exploratory sweep for **Ridge, Random Forest, and XGBoost** to see what improves next-day `Overall_Craving_Score` prediction. Start with the current 23-feature reference. Test refined hyperparameter grids, feature-group ablation, greedy backward elimination, permutation-based feature ranking, and PCA. Try Lasso and Elastic Net as linear alternatives, and test early stopping for XGBoost.

Use the existing chronological folds and identical scoring rows. Fit preprocessing and feature selection within each training fold, and use a separate chronological slice for early stopping. Rank candidates by pooled MAE, then evaluate the best configurations on days 21–25 against the current models and the historical median. Report the settings, retained features or components, and MAE change. Keep days 26–30 reserved for the final test.

### Message 002

**Assistant update** · source event `16`.

I’ll locate the current 23-feature pipeline, reproduce its fold scores, then run the sweep and compare the selected configurations on days 21–25. I’ll keep days 26–30 out of the analysis.

### Message 003

**Assistant update** · source event `44`.

I found the experiment and its three published folds. They share 9,888 scoring rows, with 4,932 observed outcomes on days 21–25. I’ll use earlier slices inside each training window for feature selection and XGBoost early stopping, so the fold scoring rows stay separate.

### Message 004

**Assistant update** · source event `104`.

The three published reference scores reproduced. The refined Ridge grid has only reduced pooled MAE from 0.527363 to 0.527356 so far. The tree grids are running, and I’ll compare the selected configurations against the historical median on days 21–25.

### Message 005

**Assistant update** · source event `141`.

The strongest result so far came from Ridge using only craving-history features. It reached 0.526604 pooled MAE versus 0.527363 for the current Ridge. The best Ridge PCA candidate scored worse at 0.552618. I’ll check how those results carry over to days 21–25.

### Message 006

**Assistant update** · source event `179`.

I independently reconstructed the historical median for all 23,990 development forecast rows from each participant’s prior scores. Random Forest backward elimination is still running. It tests every possible single-feature removal at each step within each training window.

### Message 007

**Assistant update** · source event `207`.

Random Forest’s best backward-elimination subset improved its pooled MAE from 0.529538 to 0.528464. The best permutation-ranked subset scored 0.529090. The sweep will finish the remaining fold comparisons before evaluating the shortlist on days 21–25.

### Message 008

**Assistant update** · source event `230`.

All 208 configurations have scored on the three folds. The best XGBoost early-stopping run improved on its 500-round control, while the backward-elimination candidate ranked higher. The 22 candidates chosen from the fold rankings are now being evaluated on days 21–25.

### Message 009

**Assistant update** · source event `254`.

PCA raised pooled MAE for all three model families at the component counts tested. On the full 23-feature reference, Lasso and Elastic Net both scored slightly better than the current Ridge. The days 21–25 comparison will show whether those gains carry forward.

### Message 010

**Assistant response** · source event `292`.

**Ridge with nine craving-history features was the best learned model.** It reduced days 21–25 MAE from **0.520618 to 0.519596**. The participant’s **historical median still performed best at 0.502332**, beating the tuned Ridge by 0.017264 craving-score points.

| Best configuration by pooled fold MAE | Pooled fold MAE | Days 21–25 MAE | MAE gain vs. current |
| --- | ---: | ---: | ---: |
| Ridge, `alpha=3`, 9 craving-history features | **0.526604** | **0.519596** | +0.001022 |
| Random Forest, 100 trees, depth 6, leaf minimum 5, all features eligible per split, 16 retained by backward elimination | 0.528464 | 0.521284 | +0.000312 |
| XGBoost, 200 rounds, depth 2, learning rate 0.06, `reg_lambda=10`, `min_child_weight=15`, 8 retained by backward elimination | 0.528471 | 0.521477 | +0.000683 |
| Lasso, `alpha=0.003`, 13 active predictors | 0.527179 | 0.520131 | +0.000488 |
| Elastic Net, `alpha=0.003`, `l1_ratio=0.9`, 13 active predictors | 0.527219 | 0.520248 | +0.000371 |

Positive gains indicate lower MAE. Lasso and Elastic Net are compared with the current Ridge.

- **Feature selection helped more than grid refinement.** The permutation-ranked forest scored 0.521218 on days 21–25, slightly ahead of the forest selected by pooled fold MAE.
- **PCA increased MAE** for all three families. The best PCA runs retained 24 components for Ridge and 12 each for Random Forest and XGBoost.
- **XGBoost early stopping improved on the matched 500-round control** from 0.523681 to 0.522683. The winning stopping rule used a separate two-day slice with patience of 15 rounds and selected 225 rounds for the refit. The current XGBoost scored 0.522159.

The sweep verified **208 configurations on the same 9,888 fold rows**, then compared the frozen shortlist and benchmark on **4,932 observed outcomes** from days 21–25. Preprocessing and feature selection stayed within each fitting window. Feature selection used a two-day slice, with tree counts capped during backward search and restored for refitting. **Days 26–30 were neither loaded nor scored.**

[Full report and retained features](../../../../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md) · [Reproduction commands](../../../../work/andres/06_experiments/README.md) · [Independent verification](../../../../work/andres/06_experiments/runs/exploratory_sweep_20261203/verification.json)

## Selected execution records

Each entry provides the source event and the available project-relevant command, selected output, or paths. Selected outputs may omit intervening lines. Tool payloads and system records remain in the source session.

<details>
<summary>File change (completed) · source event 67</summary>

Source event `67` · after [message 003](#message-003).

~~~text
work/andres/06_experiments/run_sweep.py
~~~

</details>

<details>
<summary>File change (completed) · source event 74</summary>

Source event `74` · after [message 003](#message-003).

~~~text
work/andres/06_experiments/run_sweep.py
~~~

</details>

<details>
<summary>File change (completed) · source event 84</summary>

Source event `84` · after [message 003](#message-003).

~~~text
work/andres/06_experiments/verify_sweep.py
~~~

</details>

<details>
<summary>File change (completed) · source event 116</summary>

Source event `116` · after [message 004](#message-004).

~~~text
work/andres/06_experiments/README.md
~~~

</details>

<details>
<summary>File change (completed) · source event 148</summary>

Source event `148` · after [message 005](#message-005).

~~~text
work/andres/06_experiments/verify_sweep.py
~~~

</details>

<details>
<summary>File change (completed) · source event 276</summary>

Source event `276` · after [message 009](#message-009).

~~~text
work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md
~~~

</details>

<details>
<summary>File change (completed) · source event 281</summary>

Source event `281` · after [message 009](#message-009).

~~~text
work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md
~~~

</details>

<details>
<summary>Shell call · source event 286</summary>

Source event `286` · after [message 009](#message-009).

~~~text
$git='[redacted local profile path]\AppData\Local\GitHubDesktop\app-3.7.1\resources\app\git\cmd\git.exe'; & $git diff --check; & $git status --short --untracked-files=all -- work/andres/06_experiments; Get-ChildItem work/andres/06_experiments/runs/exploratory_sweep_20261203 -File | Select-Object Name,Length

Recorded exit code(s): 0, 0
{"status":"fulfilled","value":{"chunk_id":"66e9d1","wall_time_seconds":4.9400534,"exit_code":0,"original_token_count":27,"output":"Study links resolve. Winning Ridge replay matched all 5000 keyed predictions using the original pipeline.\r\n"}}
~~~

</details>
