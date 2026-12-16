# Data

This project uses the Gait in Parinson's Disease Database from PhysioNet.

Dataset:
https://physionet.org/content/gaitpdb/1.0.0/

PhysioNet identifier: 
gaitpdb

Version: 
1.0.0

DOI: 
https://doi.org/10.13026/C24H3N

Access type:
Open Access

License:
Open Data Commons Attribution License v1.0.

## Data description
The dataset contains gait recordings from 93 patients with Parkinson's disease and 73 healthy control subjects. The recordings include vertical ground reaction force (VGRF) measurements collected using 8 sensors under each foot (16 sensors in total).

Sampling frequency: 100 Hz.

Each data file contains 19 columns:

- Column 1: Time (seconds).
- Columns 2–9: VGRF measurements from the left foot.
- Columns 10–17: VGRF measurements from the right foot.
- Column 18: Total force under the left foot.
- Column 19: Total force under the right foot.

## Data access
The data are not included in this repository. The dataset can be downloaded directly from PhysioNet. After downloading, the files will be stored locally in the data/raw/ directory.

## Data loading
The dataset files are provided in plain text (.txt) format. The Python pandas package is used to load the data.

Example:

```python
import pandas as pd

data = pd.read_csv("data/raw/GaCo01_01.txt", sep=r"\s+", header=None)

## Citation
Hausdorff, J. (2008). Gait in Parkinson's Disease (Version 1.0.0). PhysioNet.

https://doi.org/10.13026/C24H3N

## Important
Always check the dataset page for citation and reuse instructions. The full dataset should not be uploaded to this repository.
