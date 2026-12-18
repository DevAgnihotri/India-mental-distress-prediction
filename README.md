# Predicting Mental Distress Using Depression and Economic Hardship — India

**Author: Dev Agnihotri**

A state-level regression study (with a district-level extension) of whether **depression prevalence** and a composite **household economic-hardship index** jointly predict **frequent mental distress** across Indian states, union territories and districts, with an interactive dashboard on real India boundaries.

> **MOCK DATA.** The health values are *synthetic* (`data/india_mock_health_dataset_20k.csv`), shaped like NFHS-style indicators. District names, codes and locations come from a real boundary file, but the relationships between measures were designed into the generator. Results demonstrate the pipeline; they are **not findings about India**.

## Research question
**Hypothesis:** states and districts with higher depression and higher household economic hardship show higher frequent mental distress. We test whether the two predictors **together** beat either one alone.

## Data
- `data/india_mock_health_dataset_20k.csv` — 20,272 rows x 13 columns = 724 districts x 28 measures, 36 states/UTs. `..._2132.csv` is a 76-district subset (2,128 rows).
- Long format, one row per district + measure: `StateName, StateCode, DistrictName, DistrictCode, Category, Measure, Data_Value_Unit, Data_Value_Type, Data_Value, Low_Confidence_Limit, High_Confidence_Limit, TotalPopulation, Geolocation`.
- `Geolocation` is the real centroid of each district polygon. About 4% of `Data_Value` cells are blank on purpose (more often in small districts; tiny UTs are kept complete).
- Boundaries: `data/geo/india_districts.geojson` (Census-2011 based district map with later updates, India's official extent). Source: github.com/udit-001/india-maps-data — check its licence before redistributing. Because it is 2011-based, newer districts are merged into their parents and some names are older spellings.

## Variables
| Role | Variable |
|---|---|
| Target | `Frequent mental distress among adults` (%) |
| Predictor 1 | `Depression among adults` (%) |
| Predictor 2 | `hardship` — mean z-score of four deprivation gaps (100 − coverage): health insurance, clean cooking fuel, women's bank account, improved sanitation (needs >= 3 of 4) |

Gap scalers (mean/sd, %): insurance 35.6/16.8, fuel 40.5/18.0, bank 10.2/5.3, sanitation 25.9/12.5.

## Method
No imputation (complete cases only) · no national/aggregate row · state values are population-weighted district means · leave-one-out (states) and leave-one-state-out (districts) cross-validation · depression-only and hardship-only baselines · state-clustered standard errors for the district model.

## Results (mock data)
**State / UT model** (n = 36):
```
distress = 8.455 + 1.015 x depression + 0.960 x hardship
```
| Model | LOO R² |
|---|---|
| Combined | **0.687** (RMSE 0.769 pp, MAE 0.597) |
| Depression only | 0.497 |
| Hardship only | 0.047 |
| Random forest benchmark | 0.411 |

**District model** (n = 656 complete districts of 724):
```
distress = 8.833 + 0.958 x depression + 0.973 x hardship
```
Leave-one-state-out R² = **0.394** (RMSE 1.333) vs depression-only 0.233 and hardship-only 0.053. District values are noisier than state means, so the district fit is weaker.

## Repository contents
```
.
├── state_level_analysis.ipynb              # state-level notebook (outputs included)
├── notebooks/district_wise_analysis.ipynb
├── scripts/
│   ├── common.py                           # data prep, hardship index, CV, clustered SEs
│   ├── build_map_data.py                   # boundaries -> india-map.js + district index
│   ├── generate_mock_data.py               # synthetic dataset (seeded)
│   ├── export_district_outputs.py          # tables, figures, outputs/model_summary.json
│   └── build_district_data.py              # -> data.js, district-data.js
├── data/ (mock CSVs) · data/geo/ (boundaries, district index)
├── outputs/{figures,tables}/               # 5 figures, 14 tables
├── index.html · styles.css · app.js · site.js
├── data.js · district-data.js · india-map.js   # generated dashboard data
└── README.md · DASHBOARD.md · CLAUDE.md
```

## Reproduce
```bash
pip install pandas numpy scipy scikit-learn matplotlib seaborn shapely
python scripts/build_map_data.py            # map + district index (only if boundaries change)
python scripts/generate_mock_data.py        # optional: regenerate the mock data
python scripts/export_district_outputs.py   # tables + figures + model_summary.json
python scripts/build_district_data.py       # dashboard data
python -m http.server 8000                  # open http://localhost:8000
```

## Limitations
- **Synthetic health data**; treat every number as a demonstration.
- **Proxy hardship**: household deprivation indicators, not measured financial stress.
- **Cross-sectional / ecological**: associations, not causes; state averages do not describe individuals.
- **Real-data gap**: India has no district-level survey measure of "frequent mental distress"; a real study needs another target or small-area estimation.
- **Boundary vintage**: Census-2011 based districts; join real data on a stable district code, not names (several names repeat).

## Acknowledgement
The study design and dashboard theme build on the open-source *Mental-Distress-Prediction* project (CDC PLACES, United States).
