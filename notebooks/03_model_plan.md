# Plan: notebook 03_model_evaluation.ipynb

> Working plan, written 20 Dec 2026. Not the final notebook.
> Research question: can swing-time variability and left-right asymmetry during
> normal walking **distinguish** (never "diagnose") people with Parkinson's from
> healthy controls, and does it still work on people from a different study?

## Input
- `data/processed/features.csv` (produced by notebook 02, by Natalia).
- Columns: `subject_id, study, group, age, gender, speed, swing_cv, swing_asymmetry`.
- Expected 162 rows (91 Parkinson's `Pt`, 71 controls `Co`), one per person.
- `subject_id` keeps the study code (e.g. `GaPt03`).

## Cell-by-cell outline

**Cell 0 - Title (markdown):** what the notebook does in 2 lines + the research
question (with the word "distinguish").

**Cell 1 - Imports:** pandas, numpy, sklearn (Pipeline, StandardScaler,
LogisticRegression, StratifiedKFold, cross_val_predict, metrics), matplotlib.
`RANDOM_STATE = 42`.

**Cell 2 - Load features:** read `data/processed/features.csv`. Sanity checks:
162 rows, 8 columns, `group` only Pt/Co, `subject_id` keeps study code. Stop if
anything is off.

**Cell 3 - Prepare X, y:**
- `y`: Pt -> 1, Co -> 0.
- Main `X`: `swing_cv`, `swing_asymmetry` (the two features the question is about).
- Keep `study` separate (needed for Test 2).

**Cell 4 - Evaluation helper:** `evaluate(y_true, y_prob)` returning ROC-AUC,
sensitivity, specificity, confusion matrix (threshold 0.5). Avoids repeating code.

**Cell 5 - Test 1 (stratified 5-fold CV):**
- Build the Pipeline (StandardScaler + LogisticRegression).
- `cross_val_predict(..., method="predict_proba")` -> out-of-fold probabilities.
- Run `evaluate` -> table + ROC curve.

**Cell 6 - Test 2 (leave-one-study-out):**
- Loop over studies: hold one out, train on the other two, predict on the held-out.
- Report per study (Ga / Ju / Si) + overall. This answers "works on another study?".

**Cell 7 - Baselines:**
- (a) speed only, (b) age only, same evaluation (Test 1 & 2).
- `speed` missing for GaPt03 -> handle (see Open decisions).
- Comparison table: our features vs speed vs age. This is the project's message
  (pilot: speed alone gave AUC 0.72-0.82, so we must show what our features add).

**Cell 8 - Paper check (markdown + 1-2 numbers):** our swing CV next to
Frenkel-Toledo 2005 (~2.80% controls, ~3.27% Parkinson's); our AUC next to
Alam 2017 (29 PD, 18 controls). One or two sentences, no reproduction.

**Cell 9 - Summary (markdown):** 3-4 bullets, plain, using "distinguish".

## Model rules (from CLAUDE.md)
- StandardScaler + LogisticRegression in one Pipeline, fitted on training data only.
- Test 1: stratified 5-fold cross-validation.
- Test 2: leave-one-study-out.
- Report ROC-AUC, sensitivity, specificity, confusion matrix.
- Do NOT tune feature rules to improve the score.

## Open decisions (confirm with Ploum)
1. Threshold 0.5 for sensitivity/specificity (ROC-AUC is threshold-free; the
   confusion matrix is not).
2. speed baseline: GaPt03 has no speed. Proposal: drop GaPt03 only from the
   speed baseline, not from the main model. Alternative: median imputation.
3. `gender` not used in the model (question is about swing features).

## Open point (from CLAUDE.md)
- Some people may appear in two studies. Re-run Test 2 without them. Do not try
  to identify anyone.
