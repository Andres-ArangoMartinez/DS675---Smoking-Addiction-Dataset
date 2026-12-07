# Pasted text attachment

Codex attachment `41f74d33-52a2-495e-8b65-cb582d0db5b6` · [transcript message 246](objective_through_final_integration_transcript.md#message-246).

Original SHA-256 `153c9606f7103039057812705acaf6bc26750cef5e24a2bea9efa7400b87802d`.

~~~text
Create a single narrated English-language HyperFrames video for DS675 Milestone 4. Aim for 7:30 within the required 5–10 minutes. Deliver a 16:9, 1080p presentation for an audience familiar with introductory machine learning. Work as a scientific editor, ML methods reviewer, data visualization designer, and motion director.

Repository
https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset

Read report/main.pdf, docs/Rubric.md, docs/methodology.md, docs/contributions.md, and presentation/README.md. Use report/sections/ for explanations, results/figures/ for visual references, and the verified CSVs and verification.json in work/andres/06_experiments/runs/final_20261203/ for final numbers. Record the repository revision used and map every numerical claim and chart to its source. If sources disagree, resolve the discrepancy before scripting the claim.

Story and visual direction

Open with a specific question in the first ten seconds. “It’s the end of the day. What helps you predict this person’s craving tomorrow?” Show a day-t timeline closing and a day-t+1 score waiting to be predicted. Introduce the title, “Forecasting Tomorrow’s Nicotine Craving,” after the hook. Let the audience discover the strongest baseline when the results appear.

Use an editorial data-story style with strong contrast, large typography, and a consistent color for the team models, adapted Kaggle Ridge, and historical median. Move the audience’s attention with timed reveals, direct labels, and simple transitions. Give each scene one main idea. Rebuild the report’s figures as readable screen graphics from verified data. Use short English narration and synchronized captions. Keep charts visible long enough to read, and use labels or shapes as well as color.

Suggested storyboard

0:00–1:15 | The question and the data
Start with one participant’s timeline, then zoom out to the full panel of 1,000 simulated participants, 30 days, 30,000 rows, and 35 columns. Define craving as the dataset’s numeric score from 0 to 10. Explain how the project builds on Kate Sazonova’s Milestone 2 question. The comparison asks what psychology and daily habits add to a forecast that already knows the participant’s profile and recent craving and nicotine-use history.

1:15–2:30 | How the experiment works
Show four labeled feature stacks: reference, plus psychology, plus habits, and plus both. Animate the chronological split: inner tuning within target days 2–20, model-family validation on days 21–25, final refit on days 2–25, and held-out testing on days 26–30. Show that transformations are learned on fitting rows and that all inputs stop at the end of the preceding day. Briefly show Ridge, Random Forest, and XGBoost. Ridge with alpha=1 was selected in development, and its settings were held fixed across the four feature variants.

2:30–3:20 | Why personal history matters
Animate two panels from the report’s training-period figure. Show pooled adjacent-day correlation of 0.859 and participant-centered correlation of −0.054 for the same 18,600 pairs. Explain in plain English what changes when each person’s typical level is removed. Use this to introduce the historical median and show how it uses only earlier observations for each forecast.

3:20–4:05 | Making Kaggle comparable
Show two timelines. Rizki Surya Nugroho’s original Kaggle notebook could use measurements from the day whose score it predicted. The 49-input Ridge adaptation uses information through the preceding day and the same fitting and scoring keys as the team models. Credit notebook version 351856888. Keep the published notebook scores in their original context. Use the cutoff-aligned adaptation in the held-out comparison chart.

4:05–5:45 | The held-out result
Show how eight methods each issued 5,000 forecasts, then scored the same 4,930 observed participant-days. Explain MAE as average prediction error in craving-score points. Use a ranked dot plot for all eight methods and highlight the reference Ridge (0.531967), adapted Kaggle Ridge (0.524710), and historical median (0.508347). Include RMSE and R² in a compact supporting graphic. Then show a separate zero-centered interval plot for the three added predictor groups, with “positive = lower MAE.” All three 95% paired participant-bootstrap intervals included zero. Explain that the observed gains were small and uncertain on these held-out days.

5:45–6:30 | What the extra experiments taught us
Label this section “Development data, days 21–25.” Tell one visual lesson from the 208-configuration sweep. The best Ridge used nine craving-history predictors, and the historical median still had lower MAE. Briefly show the five-person pilot: individual Ridge improved error for one of five sampled participants. Describe it as a small exploratory check.

6:30–7:30 | Takeaway, demonstration, and credits
Answer the opening question for these previously observed simulated participants. Explain the project’s contribution: a strict next-day cutoff, a fixed comparison of added predictor groups, and a matched Kaggle benchmark. Include a short demonstration that follows one forecast from prior-day inputs to a scored participant-day, then show where the viewer can find the recorded verification in the repository. End with the report and repository links, documented team contributions, external sources, and AI assistance.

Team participation and delivery

Plan substantive speaking segments for Kate Sazonova, Nahreg Rastguelenian, and Andres Arango Martinez. Mark speaker assignments as proposed until confirmed. Use their actual recordings for the final group video. If recordings are pending, provide a timed script and clearly identified draft placeholders. Credit research and coding contributions according to the repository record and credit presentation work once performed.

Build an editable HyperFrames project with a timed storyboard, speaker script, chart sources, English captions, and reproducible render instructions. Review the preview with the team. Before delivering the MP4, run HyperFrames checks and inspect the rendered video for readable charts, accurate values, caption timing, clear audio, and a total duration of 5–10 minutes. Provide the video link for the report and a short English description for the Week 14 discussion post.
~~~
