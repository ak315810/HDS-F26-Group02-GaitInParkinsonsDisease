# Repeats every measurement of notebooks/final/03_model_evaluation.ipynb from features.csv
# (the output of 02_gait_features) and prints the results. The code is the code of 03;
# the plots of 03 are left out, and print() replaces display().
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, roc_auc_score

RANDOM_STATE = 42   # seed for the 5 folds of Test 1 (03, section 1)
THRESHOLD = 0.50    # probability >= 0.50 -> Parkinson's group (03, section 1)
SWING_FEATURES = ["swing_cv", "swing_asymmetry"]
STUDIES = ["Ga", "Ju", "Si"]

# 03, section 2: the feature table
features = pd.read_csv("features.csv")
print("Rows:", len(features), "| different people:", features["subject_id"].nunique())
print("\nPeople per study and group:")
print(pd.crosstab(features["study"], features["group"]))

# 03, section 3: the two swing features per study and group
print("\nMedian per study and group in %:")
print(features.groupby(["study", "group"])[SWING_FEATURES].median().round(2))

# 03, section 4: the label and the grouping variable
y = (features["group"] == "Parkinson").astype(int)   # Parkinson's = 1, control = 0
groups = features["study"]                           # grouping variable for Test 2
print("\ny = 1 (Parkinson's):", (y == 1).sum(), "| y = 0 (Controls):", (y == 0).sum())


# 03, section 5: the model and the two functions
def make_model():
    # every step is fitted on the training people only
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),   # fills in the missing speed of GaPt03
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000)),
    ])


def out_of_fold_probabilities(columns, splits):
    # probability of the Parkinson's group for every person, from a model that did not see this person
    X = features[columns]
    probability = pd.Series(np.nan, index=features.index)
    for train_idx, test_idx in splits:
        model = make_model()
        model.fit(X.iloc[train_idx], y.iloc[train_idx])
        probability.iloc[test_idx] = model.predict_proba(X.iloc[test_idx])[:, 1]
    return probability


def evaluate_at_threshold(y_true, probability, threshold=THRESHOLD):
    # confusion-matrix metrics at one threshold, ROC-AUC over all thresholds 
    pred = (probability >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    return {
        "roc_auc": roc_auc_score(y_true, probability),
        "sensitivity": tp / (tp + fn),
        "specificity": tn / (tn + fp),
        "TP": tp,
        "FN": fn,
        "TN": tn,
        "FP": fp,
    }


# 03 //  section 6: Test 1, 5-fold cross-validation
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
cv_splits = list(cv.split(features, y))
prob_cv = out_of_fold_probabilities(SWING_FEATURES, cv_splits)
result_cv = evaluate_at_threshold(y, prob_cv)

print("\nTest 1, all 162 people:")
print(pd.DataFrame([result_cv]).round(2))
for _, test_idx in cv_splits:
    fold_auc = roc_auc_score(y.iloc[test_idx], prob_cv.iloc[test_idx])
    print("Test fold:", len(test_idx), "people | ROC-AUC:", round(fold_auc, 2))

# 03 // section 7: coefficients of the model fitted on all 162 people
model_all = make_model()
model_all.fit(features[SWING_FEATURES], y)
coefficients = model_all.named_steps["model"].coef_[0]
print("\nCoefficients (model fitted on all 162 people):")
print(pd.DataFrame({"feature": SWING_FEATURES, "coefficient": coefficients}).round(2))

# 03 // section 8: Test 2, leave one study out
print()
study_splits = []
for study in STUDIES:
    train_idx = np.where(groups != study)[0]
    test_idx = np.where(groups == study)[0]
    assert not set(groups.iloc[train_idx]) & set(groups.iloc[test_idx])   # no study in both
    study_splits.append((train_idx, test_idx))
    print(f"Train on {sorted(set(groups.iloc[train_idx]))} ({len(train_idx)} people) -> test on {study} ({len(test_idx)} people)")

prob_study = out_of_fold_probabilities(SWING_FEATURES, study_splits)

rows = []
for study in STUDIES:
    test_idx = np.where(groups == study)[0]
    result = evaluate_at_threshold(y.iloc[test_idx], prob_study.iloc[test_idx])
    result["test study"] = study
    rows.append(result)

result_study = pd.DataFrame(rows).set_index("test study")
print("\nTest 2, one test study at a time:")
print(result_study.round(2))

# 03, section 9: comparison with walking speed and age
MODELS = {
    "swing features": SWING_FEATURES,
    "speed only": ["speed"],
    "age only": ["age"],
    "speed + swing features": ["speed"] + SWING_FEATURES,
}

rows = []
for name in MODELS:
    columns = MODELS[name]
    prob_1 = out_of_fold_probabilities(columns, cv_splits)      # Test 1
    prob_2 = out_of_fold_probabilities(columns, study_splits)   # Test 2
    row = {"model": name, "Test 1": roc_auc_score(y, prob_1)}
    for study in STUDIES:
        test_idx = np.where(groups == study)[0]
        row[f"Test 2: {study}"] = roc_auc_score(y.iloc[test_idx], prob_2.iloc[test_idx])
    rows.append(row)

comparison = pd.DataFrame(rows).set_index("model")
print("\nROC-AUC (0.50 = no useful ranking, 1.00 = perfect ranking):")
print(comparison.round(2))
