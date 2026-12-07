# Pasted text attachment

Codex attachment `5a90f42f-efda-4159-9259-296f721815fd` · [transcript message 007](nicotine_craving_literature_review_transcript.md#message-007).

The [original evidence placeholder](empty_followup_attachment.txt) is zero bytes. This copy comes from the local Codex attachment referenced in the conversation.

Original SHA-256 `46404317766547bbaa511be8eebac88240bdb0708a698ea5e941f0540291e1e4`.

~~~text
Este segundo prompt está orientado a **descubrir y organizar categorías de antecedentes**. Además de buscar fuentes, pide construir una taxonomía que ayude a perfilar el estado del arte y a ubicar nuestro proyecto dentro de él.

```text
Act as a research librarian, systematic literature reviewer, and machine
learning researcher. Conduct an independent, deep investigation of prior work
related to nicotine craving, anxiety, behavioral dynamics, and predictive
modeling.

Your objective is not only to find sources. You must also develop an
evidence-based taxonomy of related work that can help us organize the
background and related-work sections of a graduate-level machine learning
mini-project.

PROJECT CONTEXT

Our project is based on the following Kaggle dataset:

“The Nicotine Craving and Anxiety Dynamics Dataset”
https://www.kaggle.com/datasets/datascikhan/the-nicotine-craving-and-anxiety-dynamics-dataset/data

The dataset appears to describe repeated participant-day observations
involving nicotine pouch use, craving, anxiety, stress, sleep, mood,
irritability, and behavioral or contextual factors. Verify its provenance,
structure, variable definitions, and whether it is synthetic before relying on
these characteristics.

We are interested in supervised predictive learning. However, our exact target,
forecast horizon, feature set, evaluation protocol, and final contribution
remain open. Do not assume that any particular design has already been adopted.

RESEARCH OBJECTIVES

1. Discover scientific publications, datasets, repositories, and other credible
   prior work related to our dataset and potential predictive tasks.

2. Identify meaningful categories of related work based on the evidence found.

3. Explain how each category relates to our project and where its relevance
   begins and ends.

4. Identify established approaches, recurring methodological weaknesses, and
   potential gaps that could help us formulate a defensible contribution.

5. Produce a traceable map of the literature that can guide further reading and
   the development of our Milestone 2 and final project.

SEARCH SCOPE

Search broadly across relevant sources, including, when accessible:

- PubMed and Europe PMC
- Google Scholar, Semantic Scholar, OpenAlex, and Crossref
- Scopus or Web of Science, if available
- Publisher and journal websites
- GitHub, GitLab, and Kaggle
- Zenodo, OSF, Figshare, and institutional repositories
- Public-health and academic data repositories
- Dissertations, conference proceedings, and relevant preprints

Use multiple search strategies:

- Exact dataset title, URL, author, filename, and distinctive column names.
- Synonyms for craving, urge, withdrawal, anxiety, stress, mood, and sleep.
- Nicotine products: cigarettes, nicotine pouches, vaping, e-cigarettes,
  smokeless tobacco, and nicotine replacement products.
- Prediction targets: craving, anxiety, lapse, relapse, smoking behavior,
  withdrawal symptoms, and cessation outcomes.
- Study designs: ecological momentary assessment, longitudinal studies,
  repeated measures, digital phenotyping, and wearable sensors.
- Methods: supervised learning, personalized models, time-series prediction,
  participant-level validation, feature selection, ablation, and
  interpretability.
- Backward and forward citation searching from the most relevant papers.
- Repository, dataset, and paper links discovered through citation chaining.

Search for both work that uses the exact Kaggle dataset and work that is
related by variables, population, research question, data structure, or method.

SUGGESTED STARTING CATEGORIES

Use the following only as initial hypotheses. Revise, merge, split, remove, or
add categories based on what the evidence actually supports.

1. Exact-dataset analyses
   - Notebooks, repositories, reports, or papers using the same Kaggle data.

2. Nicotine craving and consumption prediction
   - Studies predicting craving intensity, future use, smoking behavior, or
     other nicotine-related outcomes.

3. Anxiety, stress, mood, and withdrawal dynamics
   - Research examining psychological and behavioral variables associated
     with nicotine use or craving.

4. Sleep, lifestyle, and contextual factors
   - Work involving sleep, caffeine, physical activity, work, social context,
     triggers, or daily routines.

5. Longitudinal and ecological momentary assessment studies
   - Repeated observations designed to study within-person or between-person
     variation over time.

6. Smoking cessation, lapse, and relapse prediction
   - Research on predicting episodes of use or return to smoking during a quit
     attempt.

7. Personalized and group-level predictive modeling
   - Comparisons of population-level, individual-level, and hybrid approaches.

8. Methodological work relevant to our analysis
   - Studies on temporal leakage, participant leakage, longitudinal
     validation, missing data, feature engineering, class imbalance, model
     interpretation, and evaluation.

9. Synthetic health-related datasets
   - Work on the generation, assessment, utility, and limitations of synthetic
     behavioral or health data, if relevant to the verified dataset provenance.

Do not force every source into a category. A source may belong to multiple
categories, but distinguish its primary role from secondary connections.

SOURCE-BY-SOURCE EXTRACTION

For each source that makes a substantive contribution to the review, record:

- Full title, author(s), year, publication venue, and source type.
- DOI or stable link.
- Publication status: peer-reviewed article, conference paper, preprint,
  dissertation, repository, dataset record, or other.
- Dataset or cohort name and whether the source reuses a cohort already
  represented elsewhere in the review.
- Population, sample size, follow-up duration, and unit of observation.
- Nicotine product or behavior studied.
- Research question and outcome.
- Variables relevant to our project and how they were measured.
- Whether the study is predictive, explanatory, descriptive, or methodological.
- For predictive studies: forecast horizon, predictors, models, validation
  design, and evaluation metrics.
- Main finding, limitations, and potential relevance to our project.
- Availability and links for data, code, codebook, or supplementary materials.
- Assigned category or categories.

Distinguish reported findings from your interpretation. State when important
details cannot be verified.

EVIDENCE AND CLASSIFICATION RULES

- Give priority to original papers, dataset records, codebooks, and source
  repositories.
- Verify links and claims directly whenever access permits.
- Classify the relationship to our dataset as one or more of:
  a. Uses the exact dataset;
  b. Uses a related dataset with overlapping variables;
  c. Addresses a related prediction target;
  d. Studies related mechanisms or associations;
  e. Provides a relevant method or evaluation framework.
- Explain the evidence for each classification.
- Do not assume that studies with similar sample sizes or authors use the same
  cohort without confirming their relationship.
- Do not infer that a related empirical dataset generated the Kaggle dataset.
- Distinguish real, synthetic, simulated, and unknown data provenance.
- Distinguish associations from predictive performance and causal claims.
- Do not treat momentary and daily measures, or cigarettes and nicotine pouches,
  as interchangeable without qualification.
- Report access limitations and distinguish “not found” from “does not exist.”
- Avoid claiming novelty solely because a search produced no match.

ANALYTICAL TASKS

A. Build a taxonomy

Develop a clear set of related-work categories grounded in the sources found.
For each category, provide:

- A concise definition and reason for inclusion.
- Typical research questions and outcomes.
- Representative sources, with direct links.
- Shared variables or methods with our project.
- Key differences from our dataset and proposed work.
- Relevance rating: high, medium, or contextual, with a brief justification.
- Remaining uncertainty or evidence gaps.

B. Map the literature

Create a matrix with rows for the most relevant sources and columns for:

- Source and year.
- Category.
- Dataset and population.
- Product or behavior studied.
- Relevant variables.
- Outcome and forecast horizon.
- Predictive method, if any.
- Validation approach, if reported.
- Data/code availability.
- Relationship to our project.

Identify clusters of papers using the same cohort or dataset.

C. Evaluate methodological precedents

Compare the strongest predictive studies on:

- Choice of target and availability of predictors at prediction time.
- Temporal ordering and forecast horizon.
- Separation of participants across training and evaluation.
- Within-person versus out-of-person generalization.
- Baselines and reported metrics.
- Missing data and class imbalance.
- Feature selection and model interpretation.
- Risk of leakage and limits to real-world applicability.

Explain whether each methodological issue is documented in a source or is
your own assessment based on the available information.

D. Develop a preliminary research-positioning map

Based on the evidence, identify:

- Questions that have already been studied extensively.
- Questions that have been studied in related real-world datasets but not yet
  verified for the exact Kaggle dataset.
- Methods already used on the exact dataset.
- Combinations of task, variables, prediction horizon, and evaluation protocol
  that may warrant further investigation.
- Claims we should avoid because the evidence does not support them.

For each possible direction, provide its relevant antecedents and explain what
must still be checked before presenting it as a new contribution.

E. Prioritize sources for our project

Recommend:

- The most important sources to read in full.
- The strongest exact-dataset repositories for Milestone 2.
- The most relevant scientific papers and related datasets.
- The best methodological references for designing a credible evaluation.
- Sources that are interesting background but should not be central.

SEARCH LOG AND REPRODUCIBILITY

Document:

- Search date and sources/platforms searched.
- Search strings or representative combinations of terms.
- Inclusion and exclusion criteria.
- How candidate sources were screened and prioritized.
- Citation-chaining steps.
- Number of results or records screened when known; do not invent counts.
- Access restrictions and other limitations.

State clearly that the review is a structured research search unless the work
actually satisfies the requirements of a formal systematic review.

REQUIRED DELIVERABLE

Write the report in Spanish, preserving original English titles, dataset names,
variable names, and technical terms when useful.

Organize it into:

1. Executive summary.
2. Verified description of the Kaggle dataset.
3. Search strategy and limitations.
4. Proposed taxonomy of related work.
5. Evidence map and comparison matrix.
6. Detailed review of the strongest sources in each relevant category.
7. Cross-cutting methodological findings.
8. Preliminary research-positioning map and possible contributions.
9. Prioritized reading list.
10. Linked bibliography and unresolved questions.

Cite each substantive claim near the claim it supports. Use stable, direct
links, preferably DOIs, original dataset records, and source repositories.
Make uncertainty visible and favor well-supported depth over a long list of
weakly related sources.
```
~~~
