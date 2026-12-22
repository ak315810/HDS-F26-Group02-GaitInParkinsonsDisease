# HDS-Group02-VGRF

## Group members

- Anna Król: `01_data_audit`
- Natalia Ciałoń: `02_gait_features`
- Ioannis Ploumakis: `03_model_evaluation`, the markdown text and its layout.
- Maria Sarafoglou: `00_introduction`

All four of us wrote `04_final_discussion` together.

---

## Research question

Can swing-time variability and left-right asymmetry during normal walking distinguish people with Parkinson's from healthy controls, and does this still work on people from a different study?

**Short answer:** yes, moderately well, and also in a study the model had not seen. The two swing features rank a person with Parkinson's above a control in about 84 of 100 random pairs (ROC-AUC 0.84), and in the three unseen studies the ROC-AUC is 0.80–0.88 (see [Results](#results) and `notebooks/final/04_final_discussion.ipynb`).

---

## Dataset

**Gait in Parkinson's Disease** (PhysioNet database: `gaitpdb`)

| Item | Value |
|---|---|
| URL | https://physionet.org/content/gaitpdb/1.0.0/ |
| Version | 1.0.0 (published 25 February 2008) |
| DOI | https://doi.org/10.13026/C24H3N |
| Access type | Open Access |
| Licence | Open Data Commons Attribution License v1.0 |
| Contributor | Jeffrey M. Hausdorff, Laboratory for Gait & Neurodynamics, Tel-Aviv Sourasky Medical Center |
| Subjects | 93 people with idiopathic Parkinson's disease, 73 healthy controls (`demographics.txt`) |
| Signal | Vertical ground reaction force (VGRF), in Newtons |
| Sensors | 8 force sensors under each foot (16 total), Infotronic insoles |
| Sampling frequency | 100 Hz |
| Recording length | walk `01`: median 121 s, shortest 40 s, longest 264 s (`01_data_audit`, 6.3) |
| Total size | approx. 288 MB uncompressed |

The data are not in this repository. To run the notebooks, download the files of `gaitpdb` 1.0.0 from the URL above and put them in `data/raw/` (306 walk files, `demographics.txt`, `SHA256SUMS.txt` and `format.txt`).

We use walk `01` (usual walking) of 162 people: 91 with Parkinson's disease and 71 controls (`01_data_audit`). The limitations of the data and of our results are in `notebooks/final/04_final_discussion.ipynb`, section 4.

---


## Reproduce the results with Docker

Docker Desktop must be running. Open a terminal in a new folder:

```text
git clone https://github.com/ak315810/HDS-F26-Group02-GaitInParkinsonsDisease.git
cd HDS-F26-Group02-GaitInParkinsonsDisease/docker_project
docker build -t semester-project .
docker run --rm semester-project
```

`docker build` creates the image from the `Dockerfile` and installs the packages of `requirements.txt`; the first build downloads Python and the packages, so wait until it finishes. `docker run` starts the container, runs `run_project.py` and prints the results below. Rebuild after changing project files.

`run_project.py` uses the code of `notebooks/final/03_model_evaluation.ipynb` on `features.csv`. The plots of 03 are not part of the Docker output.

Docker does not need the raw data: `docker_project/features.csv` is a copy of the output of `01_data_audit` → `02_gait_features`. `docker build` needs an internet connection to download Python and the packages.

---

## Results

Expected output of `docker run --rm semester-project`:

```text
Rows: 162 | different people: 162

People per study and group:
group  Control  Parkinson
study                    
Ga          18         28
Ju          24         28
Si          29         35

Median per study and group in %:
                 swing_cv  swing_asymmetry
study group                               
Ga    Control        3.19             1.58
      Parkinson      4.30             2.80
Ju    Control        2.37             2.42
      Parkinson      3.78             3.97
Si    Control        2.81             1.26
      Parkinson      3.25             4.67

y = 1 (Parkinson's): 91 | y = 0 (Controls): 71

Test 1, all 162 people:
   roc_auc  sensitivity  specificity  TP  FN  TN  FP
0     0.84          0.7          0.8  64  27  57  14
Test fold: 33 people | ROC-AUC: 0.77
Test fold: 33 people | ROC-AUC: 0.84
Test fold: 32 people | ROC-AUC: 0.88
Test fold: 32 people | ROC-AUC: 0.82
Test fold: 32 people | ROC-AUC: 0.92

Coefficients (model fitted on all 162 people):
           feature  coefficient
0         swing_cv         2.30
1  swing_asymmetry         1.25

Train on ['Ju', 'Si'] (116 people) -> test on Ga (46 people)
Train on ['Ga', 'Si'] (110 people) -> test on Ju (52 people)
Train on ['Ga', 'Ju'] (98 people) -> test on Si (64 people)

Test 2, one test study at a time:
            roc_auc  sensitivity  specificity  TP  FN  TN  FP
test study                                                   
Ga             0.80         0.75         0.61  21   7  11   7
Ju             0.86         0.71         0.88  20   8  21   3
Si             0.88         0.71         0.90  25  10  26   3

ROC-AUC (0.50 = no useful ranking, 1.00 = perfect ranking):
                        Test 1  Test 2: Ga  Test 2: Ju  Test 2: Si
model                                                             
swing features            0.84        0.80        0.86        0.88
speed only                0.76        0.78        0.82        0.72
age only                  0.57        0.52        0.58        0.63
speed + swing features    0.86        0.81        0.88        0.87
```

In words:

- **Test 1** (5-fold cross-validation, all 162 people): ROC-AUC 0.84. At the threshold 0.50, 64 of the 91 people with Parkinson's are found (sensitivity 0.70) and 57 of the 71 controls are recognised as controls (specificity 0.80).
- **Test 2** (train on two studies, test on the third): ROC-AUC 0.80 (`Ga`), 0.86 (`Ju`) and 0.88 (`Si`).
- **Comparison:** the swing features are better than walking speed alone in Test 1 (0.84 against 0.76) and in all three test studies. Age alone gives 0.57 in Test 1.

What these numbers mean, and what limits them, is in `notebooks/final/04_final_discussion.ipynb`.

---

## Run the notebooks (optional)

The notebooks were run with Python 3.13 and the packages in `requirements.txt` (root of the repository):

```text
python -m pip install -r requirements.txt
```

Put the data in `data/raw/` (see [Dataset](#dataset)) and run the notebooks in `notebooks/final/` in this order: `01_data_audit` → `02_gait_features` → `03_model_evaluation`. `01_data_audit` reads `SHA256SUMS.txt` and `demographics.txt` from PhysioNet, so it needs an internet connection.

## Use of generative AI

Explanations of the lecture material, help with explaining and writing the code correctly, checking the English wording, final check of the notebooks and of the Docker files (`run_project.py`), help with writing this README.md. 

The analysis choices, the code cells and the interpretation of the results are our own.
