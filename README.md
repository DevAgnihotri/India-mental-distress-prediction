<div align="center">

# Wellbeing India

### Predicting Mental Distress from Depression & Economic Hardship

**An interactive India dashboard + reproducible modeling pipeline for state/UT and district-level mental-distress forecasting — built on synthetic health data over real boundaries.**

<p>
  <img alt="Status" src="https://img.shields.io/badge/status-research_prototype-8e2a23?style=for-the-badge" />
  <img alt="Data" src="https://img.shields.io/badge/data-synthetic%20mock-6b5d3f?style=for-the-badge" />
  <img alt="Dashboard" src="https://img.shields.io/badge/dashboard-static%20HTML%2FCSS%2FJS-3d6b3d?style=for-the-badge" />
  <img alt="Model" src="https://img.shields.io/badge/model-cross--validated%20OLS-1a1f2c?style=for-the-badge" />
  <img alt="Build" src="https://img.shields.io/badge/build-none-f4ede0?style=for-the-badge&labelColor=8a7f6a" />
</p>

<p>
  <b>Author:</b> Dev Agnihotri &nbsp;·&nbsp; <b>Focus:</b> Depression & mental distress forecast &nbsp;·&nbsp; <b>2026</b>
</p>

</div>

> [!CAUTION]
> **MOCK DATA — NOT REAL FINDINGS.** All health values in this project are *synthetic* (`data/india_mock_health_dataset_20k.csv`), generated to resemble NFHS-style district indicators. District names/codes/locations come from real boundary files, but the relationships between measures were designed into the generator. **Do not interpret these numbers as evidence about real mental health in India.**

---

<div align="center">
  <img src="outputs/figures/dashboard_preview.png" alt="Wellbeing India dashboard preview" width="100%" />
  <p><sub><b>Real dashboard preview</b> — actual local render of the interactive Wellbeing India dashboard (synthetic data, real boundaries).</sub></p>
</div>

## Table of Contents

- [Overview](#overview)
- [What This Project Explores](#what-this-project-explores)
- [Key Results (Mock Data)](#key-results-mock-data)
- [Dashboard](#dashboard)
- [How It Works](#how-it-works)
- [Repository Structure](#repository-structure)
- [Quick Start](#quick-start)
- [Data & Variables](#data--variables)
- [Models](#models)
- [Outputs](#outputs)
- [Design System](#design-system)
- [Limitations](#limitations)
- [Acknowledgement](#acknowledgement)

---

## Overview

**Wellbeing India** is a static, no-build web dashboard that forecasts **frequent mental distress** across Indian **states/UTs** and **districts** using two signals:

| Signal | What it represents |
|---|---|
| **Depression prevalence** | `% of adults reporting depression` (synthetic) |
| **Household economic hardship** | Composite deprivation index (insurance, clean cooking fuel, women's bank account, sanitation) |

The project combines:
- a **reproducible Python pipeline** (data generation, modeling, exports, map build),
- a **vanilla HTML/CSS/JS dashboard** with real India map boundaries,
- and a clear **cross-validated modeling story** (combined model vs. single-predictor baselines).

## What This Project Explores

**Research question:** Do places with higher depression and higher household economic hardship also show higher frequent mental distress — and does using both signals together predict better than either one alone?

This framing matters because depression and material hardship capture different sides of distress risk:
- **Depression** is a direct mental-health signal.
- **Hardship** captures structural/household deprivation pressure.
- **Combined model** tests whether both together explain more than a single lens.

## Key Results (Mock Data)

> These metrics are from the synthetic pipeline and are included to demonstrate the method — not to make real-world claims.

### State / UT model (n = 36)

```text
distress = 8.455 + 1.015 × depression + 0.960 × hardship
```

| Model | LOO R² | Notes |
|---|---:|---|
| **Depression + Hardship (combined)** | **0.687** | RMSE 0.769 pp · MAE 0.597 pp |
| Depression only | 0.497 | Single-predictor baseline |
| Hardship only | 0.047 | Single-predictor baseline |
| Random forest benchmark | 0.411 | Non-linear benchmark |

### District model (n = 656 complete of 724, 36 states/UTs)

```text
distress = 8.833 + 0.958 × depression + 0.973 × hardship
```

| Model | LOSO R² | Notes |
|---|---:|---|
| **Depression + Hardship (combined)** | **0.394** | RMSE 1.333 pp · MAE 1.052 pp |
| Depression only | 0.233 | Single-predictor baseline |
| Hardship only | 0.053 | Single-predictor baseline |

**Read this honestly:** district-level values are noisier than state averages, so the district fit is weaker (and that is reported, not hidden).

<div align="center">
  <img src="outputs/figures/state_observed_vs_predicted.png" alt="State observed vs predicted mental distress" width="860" />
  <p><i>State model: observed vs. predicted frequent mental distress (leave-one-out cross-validation).</i></p>
</div>

## Dashboard

The dashboard is a static app (no framework, no build step, no map/chart libraries) that lets you:

- **Explore the India map** (real state + district boundaries rendered as inline SVG).
- **Toggle State ↔ District** views.
- **Select a state/UT or district** to inspect local values.
- **Run the forecaster** by adjusting depression and hardship inputs.
- **Compare against baselines** (combined vs. depression-only vs. hardship-only).
- **See ranked boards** for highest/lowest distress and model fit context.
- **View small UT chips** for easy selection of compact territories.

### Visuals (analysis outputs)

<table>
  <tr>
    <td align="center" width="50%">
      <img src="outputs/figures/district_observed_vs_predicted.png" alt="District observed vs predicted" width="420" /><br/>
      <sub><b>District observed vs predicted</b> (LOSO CV)</sub>
    </td>
    <td align="center" width="50%">
      <img src="outputs/figures/district_measure_correlations.png" alt="District measure correlations" width="420" /><br/>
      <sub><b>Measure correlations</b> (synthetic dataset)</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="outputs/figures/district_measure_distributions.png" alt="District measure distributions" width="420" /><br/>
      <sub><b>Measure distributions</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="outputs/figures/district_residual_diagnostics.png" alt="District residual diagnostics" width="420" /><br/>
      <sub><b>Residual diagnostics</b></sub>
    </td>
  </tr>
</table>

## How It Works

```mermaid
flowchart LR
    A["Real boundaries\n(data/geo/india_districts.geojson)"] --> B["build_map_data.py\nproject to SVG paths"]
    C["generate_mock_data.py\nsynthetic NFHS-style health data"] --> D["export_district_outputs.py\nmodeling + CV + tables + figures"]
    B --> E["india-map.js\n+ district_index.csv"]
    D --> F["outputs/model_summary.json\n+ figures/tables"]
    F --> G["build_district_data.py\npack dashboard data"]
    E --> G
    G --> H["data.js + district-data.js"]
    H --> I["Static Dashboard\nindex.html + styles.css + app.js"]
```

### Pipeline scripts

| Script | Purpose |
|---|---|
| `scripts/build_map_data.py` | Converts district/state GeoJSON into projected SVG paths (`india-map.js`) and district index |
| `scripts/generate_mock_data.py` | Generates seeded synthetic health dataset (20k + 2k subset) |
| `scripts/export_district_outputs.py` | Runs analysis, cross-validation, exports figures/tables/model summary |
| `scripts/build_district_data.py` | Builds dashboard-ready `data.js` and `district-data.js` |
| `scripts/common.py` | Shared data prep, hardship index, CV, clustered SE helpers |

## Repository Structure

```text
.
├── index.html                      # Dashboard UI
├── styles.css                      # Visual system / layout
├── app.js                          # Dashboard logic + interactions
├── site.js                         # Author/focus credit config
├── data.js                         # Generated state-level dashboard data + model meta
├── district-data.js                # Generated district-level dashboard data
├── india-map.js                    # Generated projected SVG map paths
├── state_level_analysis.ipynb      # State-level analysis notebook
├── notebooks/
│   └── district_wise_analysis.ipynb
├── scripts/
│   ├── common.py
│   ├── build_map_data.py
│   ├── generate_mock_data.py
│   ├── export_district_outputs.py
│   └── build_district_data.py
├── data/
│   ├── india_mock_health_dataset_20k.csv
│   ├── india_mock_health_dataset_2132.csv
│   └── geo/
│       ├── india_districts.geojson
│       └── district_index.csv
├── outputs/
│   ├── model_summary.json
│   ├── figures/
│   └── tables/
└── README.md
```

## Quick Start

### 1) Run the dashboard locally

No build step. Just serve the repo root:

```bash
python -m http.server 8000
```

Then open: `http://localhost:8000`

### 2) Reproduce the data + model outputs

```bash
pip install pandas numpy scipy scikit-learn matplotlib seaborn shapely

python scripts/build_map_data.py            # rebuild map + district index (if boundaries change)
python scripts/generate_mock_data.py        # optional: regenerate synthetic mock data
python scripts/export_district_outputs.py   # tables + figures + outputs/model_summary.json
python scripts/build_district_data.py       # dashboard data (data.js + district-data.js)
```

> [!TIP]
> If you only want to view the dashboard, you do **not** need to rerun the Python pipeline. The generated dashboard files are already in the repo.

## Data & Variables

### Source files (synthetic health data)

- `data/india_mock_health_dataset_20k.csv` — **20,272 rows** (724 districts × 28 measures), 36 states/UTs
- `data/india_mock_health_dataset_2132.csv` — **2,128 rows** (76-district subset)

The data is in long format (one row per district × measure) with columns including:
`StateName, StateCode, DistrictName, DistrictCode, Category, Measure, Data_Value_Unit, Data_Value_Type, Data_Value, Low_Confidence_Limit, High_Confidence_Limit, TotalPopulation, Geolocation`.

### Modeling variables

| Role | Variable | Details |
|---|---|---|
| Target | `Frequent mental distress among adults` | Percentage (%) |
| Predictor 1 | `Depression among adults` | Percentage (%) |
| Predictor 2 | `hardship` | Mean z-score of 4 deprivation gaps (0 = average district) |

### Hardship index (composite)

`hardship` is the mean z-score of four deprivation gaps (coverage required: >= 3 of 4):

1. Health insurance gap
2. Clean cooking fuel gap
3. Women's bank account gap
4. Improved sanitation gap

Gap scalers (mean / sd, %): insurance `35.63 / 16.78`, fuel `40.46 / 18.03`, bank `10.16 / 5.26`, sanitation `25.87 / 12.47`.

## Models

### Method (locked)

- **No imputation** (complete cases only)
- **No national aggregate row**
- **Population-weighted** state means from districts
- **Cross-validation**: LOO (states), LOSO by state (districts)
- **Baselines always shown**: depression-only and hardship-only
- **Clustered standard errors** for district model (state clusters)
- **Benchmark**: random forest (state-level)

### Model coefficients (from `outputs/model_summary.json`)

| Level | Intercept | Depression | Hardship | n | CV R² | CV RMSE |
|---|---:|---:|---:|---:|---:|---:|
| State / UT | 8.455 | 1.015 | 0.960 | 36 | 0.687 | 0.769 |
| District | 8.833 | 0.958 | 0.973 | 656 | 0.394 | 1.333 |

## Outputs

The pipeline exports analysis artifacts to `outputs/`:

- `outputs/model_summary.json` — canonical model coefficients/metrics used by the dashboard build
- `outputs/figures/` — plots (observed vs predicted, distributions, correlations, residual diagnostics)
- `outputs/tables/` — model comparisons, coefficients, predictions, diagnostics, missingness summaries

Examples:
- `outputs/figures/state_observed_vs_predicted.png`
- `outputs/figures/district_observed_vs_predicted.png`
- `outputs/tables/state_model_comparison.csv`
- `outputs/tables/district_model_comparison.csv`

## Design System

The dashboard keeps a warm, editorial "paper" aesthetic (no dark/glass UI, no 3D, no chart libraries).

| Token | Value | Role |
|---|---|---|
| `--paper` | `#f4ede0` | Page background |
| `--panel` | `#fbf6ea` | Cards/panels |
| `--ink` | `#2a2418` | Primary text |
| `--muted` | `#8a7f6a` | Secondary text |
| `--rule` | `#d9cdb3` | Borders/rules |
| `--wine` | `#8e2a23` | Accent / higher distress |
| `--sage` | `#3d6b3d` | Accent / lower distress |
| `--navy` | `#1a1f2c` | Dark callouts |

Typography: **Source Serif 4** (headings), **Inter Tight** (UI), **JetBrains Mono** (numeric/meta).

## Limitations

- **Synthetic health data:** results demonstrate the pipeline, not real population findings.
- **Proxy hardship:** household deprivation indicators are not a direct measure of financial stress.
- **Cross-sectional / ecological:** associations only; not causal; aggregates do not describe individuals.
- **Real-data gap:** India lacks a district-level survey measure of "frequent mental distress" in the same form; a real study would need a different target or small-area estimation.
- **Boundary vintage:** district boundaries are Census-2011 based (newer districts may be merged; some names use older spellings). Join real data by stable district codes, not names.
- **Missingness:** ~4% missing values by design in the synthetic data (small districts more often); tiny UTs kept complete.

## Acknowledgement

The study design and dashboard theme build on the open-source *Mental-Distress-Prediction* project (CDC PLACES, United States).

Boundaries: Census-2011 based district map (Survey of India extent), via the `india-maps-data` project. **Check the source license before redistributing boundary data.**

---

<div align="center">

**Built by Dev Agnihotri** · Depression & mental distress forecast · 2026

<sub>Static dashboard · Reproducible pipeline · Mock data, real boundaries</sub>

</div>
