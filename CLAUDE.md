# Project context: Group 02, Health Data Science (SDU)

## How to work with me
- Reply in Greek. Keep code, comments and notebook text in English.
- I am a beginner in Python and weak in maths. Explain in plain words first, then give the technical term.
- Work in small steps. Show me the plan before you edit anything.
- Do not commit, push, merge or delete without asking me.
- Tell me directly if something is wrong.

## Research question
Can swing-time variability and left-right asymmetry during normal walking distinguish people with Parkinson's from healthy controls, and does this still work on people from a different study?

Say "distinguish", never "diagnose".

## Data
- PhysioNet gaitpdb 1.0.0, local copy in data/raw/ (306 walks, 100 Hz). Never commit it.
- Three studies: Ga, Ju, Si. Pt = Parkinson's, Co = control.
- Use only walk 01 (usual walking).
- Exclude GaPt18_01, JuPt01_01, JuCo26_01 (files identical to another file).
- Expected: 162 people, 91 Parkinson's and 71 controls. One row per person.
- subject_id must keep the study code: GaPt03, not Pt03.

## Feature rules
- Remove the first and last 5 s.
- Foot contact = total force above 50 N.
- Ignore swings and contacts shorter than 0.1 s.
- Swing time = from the end of one contact to the start of the next, same foot.
- Keep strides whose stride time and swing time are both within 3 scaled MAD of that foot's median.
- swing_cv = SD / mean * 100 of swing time per foot, then the mean of both feet.
- swing_asymmetry = |left - right| / mean(left, right) * 100, using the mean swing time of each foot.
- Do not tune these rules to get a better score.

## Model
- StandardScaler + LogisticRegression in one Pipeline, fitted on training data only.
- Test 1: stratified 5-fold cross-validation.
- Test 2: leave-one-study-out (train on two studies, test on the third).
- Report ROC-AUC, sensitivity, specificity, confusion matrix.
- Baselines: walking speed only, age only. Speed_01 is missing for GaPt03.

## Papers
- We use papers only to check that our own numbers are reasonable. No literature review, no strict reproduction.
- Frenkel-Toledo et al. 2005, J NeuroEng Rehabil 2:23, Table 2 (walking on ground, comfortable speed): swing time CV controls 2.80%, Parkinson's 3.27%. The paper uses swing as % of stride and the right foot only, so expect small differences. One sentence in 04.
- Alam et al. 2017, PLoS ONE (29 Parkinson's, 18 controls): to check our model results.

## Pilot numbers (rough check, not results; do not copy into the project)
- Si medians for swing CV: controls about 2.8%, Parkinson's about 3.4%.
- Stride-time variability was close to chance in Ga, so we use swing time.
- Speed alone gave AUC 0.72-0.82, so we must show what our features add.

## Planned split (still to be confirmed with the group)
- Maria: notebooks/01_data_audit.ipynb -> data/processed/cohort.csv, requirements.txt
- Anna: notebooks/02_gait_features.ipynb -> data/processed/features.csv
- Natalia: notebooks/03_model_evaluation.ipynb
- Me (Ploum): main branch, README, texts, paper comparison, discussion, Dockerfile
- features.csv columns: subject_id, study, group, age, gender, speed, swing_cv, swing_asymmetry

## State of the repo (17 Dec 2026)
- Latest notebook: group_2_midterm_presentation.ipynb. It exists only on my computer, not on GitHub. It covers loading, audit and preprocessing. No features or model yet.
- annie-branch: notebooks/annie.ipynb has detect_contact_events(). Reuse it, but it uses 20 N, does not trim and keeps false short swings.
- anna-branch (GitHub only): good notebook structure and data/README.md. Do NOT merge: it deletes the main notebook, merges different people into 70 IDs, and removes data/raw/ from .gitignore.
- Missing: src/, requirements.txt, Dockerfile, data/README.md on main.

## Open points
- I do not know yet whether the project was submitted on 7 December or is still open.
- Some people may appear in two studies (same sex, height, weight, similar age). Re-run test 2 without them. Do not try to identify anyone.

## First task
Read the repo without changing anything. Then tell me in Greek:
1. what you understood,
2. anything here that does not match the files,
3. the first small step for my part.