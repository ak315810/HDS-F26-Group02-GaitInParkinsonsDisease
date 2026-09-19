# HDS-F26-Group02-IDKYetProject

## Group members

- Anna Król
- Natalia Ciałoń
- Ioannis Ploumakis
- Maria Sarafoglou

---

## Project topic

**Working title:** Analysis of vertical ground reaction force (VGRF) during gait in
Parkinson's disease patients versus healthy controls.

**Status:** topic direction chosen, exact research question not finalised yet.

---

## Dataset

**Gait in Parkinson's Disease** (PhysioNet database slug: `gaitpdb`)

| Item | Value |
|---|---|
| URL | https://physionet.org/content/gaitpdb/1.0.0/ |
| Version | 1.0.0 (published 25 February 2008) |
| DOI | https://doi.org/10.13026/C24H3N |
| Access type | Open Access |
| Licence | Open Data Commons Attribution License v1.0 |
| Contributor | Jeffrey M. Hausdorff, Laboratory for Gait & Neurodynamics, Tel-Aviv Sourasky Medical Center |
| Subjects | 93 patients with idiopathic Parkinson's disease, 73 healthy controls |
| Signal | Vertical ground reaction force (VGRF), in Newtons |
| Sensors | 8 force sensors under each foot (16 total), Infotronic insoles |
| Sampling frequency | 100 Hz |
| Recording length | approx. 2 minutes of walking at self-selected pace |
| Total size | approx. 288 MB uncompressed |

Download instructions, file naming rules and the column layout are in
[`data/README.md`](data/README.md).

### Why this dataset

This dataset fits the project because it is real clinical sensor data with a clear,
labelled comparison group (93 Parkinson's patients vs. 73 healthy controls). The files
themselves are plain text sampled at a constant 100 Hz, so the loading and slicing skills
from Lecture 1 transfer directly and we can spend our time on the analysis instead of on
file formats.

### Limitations

The main limitation is sample size and generalisability. With only 166 subjects collected
at a single clinical site (Tel-Aviv Sourasky Medical Center), findings may not generalise
well to broader or more diverse populations, and the dataset is not large enough for
approaches like deep learning without careful validation.

---

## Repository structure

```text
.
├── README.md
├── .gitignore
├── data/
│   ├── README.md          # dataset documentation and download instructions
│   ├── raw/               # downloaded PhysioNet files — NOT committed
│   └── processed/         # derived tables — NOT committed
├── notebooks/             # exploratory and analysis notebooks
├── src/                   # reusable loading / feature functions
└── results/
    └── figures/
```

---

## Project status

- Lecture 1: repository created.
- Lecture 2: Open Access dataset selected and documented (`gaitpdb`).
