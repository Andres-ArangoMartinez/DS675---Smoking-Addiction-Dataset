# Compare individual and shared Ridge models

**Dates (New York)** 2026-12-03.  
**Original session** [Open in Codex](codex://threads/01a23d74-dcd9-76f1-93dc-c79177464963) · `01a23d74-dcd9-76f1-93dc-c79177464963`.  
**Recovery source** Codex rollout `sessions/2026/12/03/rollout-2026-12-03T14-49-58-01a23d74-dcd9-76f1-93dc-c79177464963.jsonl`.

**Available dialogue** 1 user messages, 3 assistant updates, and 1 assistant responses.
**Publication review** Marked redactions cover host path (1), local profile path (1).

### Message 001

**Andres (user)** · source event `13`.

Run an exploratory comparison in `work/andres/06_experiments/` to see whether **one model per participant predicts next-day craving better than one shared model**.

Use the same prepared data and profile-and-history predictors for both approaches. Randomly order eligible participants without replacement using seed `42`, and start with the first **5**. Fit one shared `Ridge(alpha=1)` model on all participants’ training records and one Ridge model per selected participant on their own training records. Use target days **2–20** for training and fit preprocessing separately on each model’s training rows. Keep the hyperparameters fixed throughout.

On validation days **21–25**, compare both predictions against each person’s same observed outcomes. Report the shared-model MAE, individual-model MAE, and historical-median MAE for each person. Average the per-person MAEs with equal weight.

If the individual models lower the average MAE and improve it for **at least 3 of the first 5 participants**, repeat the same procedure with the **next 10** in the random order. Report the two groups separately and reserve days **26–30** for the team’s final test.

### Message 002

**Assistant update** · source event `16`.

I’ll locate the prepared data and the existing profile-and-history pipeline, then run the five-participant comparison and check whether it meets the rule for continuing.

### Message 003

**Assistant update** · source event `40`.

The prepared export includes the profile-and-history predictors and a historical median calculated through each forecast origin. I’ll shuffle the sorted IDs of participants with observed outcomes in both periods, then reuse the shared Ridge fit if the comparison advances to the next ten.

### Message 004

**Assistant update** · source event `109`.

The individual models improved MAE for 1 of the first 5 participants, and their average MAE was higher. The run stopped at five. I’ll independently check the sampled IDs, forecasts, and reported errors before writing up the result.

### Message 005

**Assistant response** · source event `147`.

The shared Ridge predicted next-day craving better on average for the first five participants. Its mean MAE was **0.5722**, compared with **0.9163** for the individual models. The historical median had the lowest mean MAE at **0.5160**.

| Participant | Shared Ridge MAE | Individual Ridge MAE | Historical-median MAE |
|---|---:|---:|---:|
| P0777 | 0.8615 | 1.0941 | 0.7200 |
| P0508 | 0.4196 | 0.8480 | 0.3600 |
| P0896 | 0.5162 | 0.4865 | 0.4800 |
| P0923 | 0.6319 | 0.9663 | 0.6500 |
| P0034 | 0.4316 | 1.1867 | 0.3700 |
| **Equal-weight mean** | **0.5722** | **0.9163** | **0.5160** |

Individual Ridge improved MAE for **1 of 5** participants and increased the mean MAE by **0.3442 craving-score points**. The continuation rule stopped the experiment before the next ten. Days **26–30** are reserved for the team’s final test.

I shuffled the sorted IDs of the 1,000 participants with observed outcomes in both periods using Python’s `random.Random(42)`. Both approaches used the same 23 profile-and-history predictors and fixed `Ridge(alpha=1)`, with preprocessing fitted separately on each model’s training rows from days 2–20. All three methods were scored against the same 25 observed outcomes on days 21–25. An independent calculation verified the forecasts and MAEs.

[Experiment report](../../../../work/andres/06_experiments/runs/participant_ridge_20261203/review.md) · [Reproducible runner](../../../../work/andres/06_experiments/run_participant_ridge.py)

## Selected execution records

Each entry provides the source event and the available project-relevant command, selected output, or paths. Selected outputs may omit intervening lines. Tool payloads and system records remain in the source session.

<details>
<summary>Shell call · source event 33</summary>

Source event `33` · after [message 002](#message-002).

~~~text
$git = '[redacted local profile path]/AppData/Local/GitHubDesktop/app-3.7.1/resources/app/git/cmd/git.exe'; & $git status --short --branch; Get-ChildItem -Force -Name '[redacted host path]/MiniProject'; Get-Content work/andres/05_data_preparation/verify_preparation.py -TotalCount 115

Recorded exit code(s): 0, 0
~~~

</details>

<details>
<summary>File change (completed) · source event 50</summary>

Source event `50` · after [message 003](#message-003).

~~~text
work/andres/06_experiments/run_participant_ridge.py
~~~

</details>

<details>
<summary>File change (completed) · source event 70</summary>

Source event `70` · after [message 003](#message-003).

~~~text
work/andres/06_experiments/README.md
~~~

</details>

<details>
<summary>File change (completed) · source event 98</summary>

Source event `98` · after [message 003](#message-003).

~~~text
work/andres/06_experiments/run_participant_ridge.py
~~~

</details>

<details>
<summary>Shell call · source event 110</summary>

Source event `110` · after [message 004](#message-004).

~~~text
$runDir = 'work/andres/06_experiments/runs/participant_ridge_20261203'; Get-Content "$runDir/participant_mae.csv"; Get-Content "$runDir/group_mae.csv"; Get-Content "$runDir/run.json" -Tail 53; Get-Content "$runDir/validation_predictions.csv" -TotalCount 4

Recorded exit code(s): 0
~~~

</details>

<details>
<summary>File change (completed) · source event 135</summary>

Source event `135` · after [message 004](#message-004).

~~~text
work/andres/06_experiments/runs/participant_ridge_20261203/review.md
~~~

</details>
