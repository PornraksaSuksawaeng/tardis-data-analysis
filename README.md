# TARDIS TGV Arrival and Delay Intelligence System

> Predictive analysis and dashboard for SNCF TGV train delays 2018 to 2025.

**Team:** Leo BELLARD, Pornraksa SUKSAWAENG, Mathis MONNIN.  
**School:** EPITECH — Bachelor Computer Science, Year 1 (B1).  
**Project duration:** 5 days.  

[![Python](https://img.shields.io/badge/Python-3.14+-blue)](https://www.python.org/downloads/)
[![Pandas](https://img.shields.io/badge/Pandas-3.0+-green)](https://pandas.pydata.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.0+-orange)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)](https://streamlit.io/)

---

## Project Overview

TARDIS is an end-to-end data science project built on official SNCF open data covering **7 years of TGV punctuality records** (2018–2025) across all high-speed routes in France.

### Key Features

- **Data Cleaning Pipeline**: Documented, reproducible cleaning of 14,000+ raw records — handling missing values, logical inconsistencies, and encoding issues
- **Exploratory Data Analysis**: 6 visualisations identifying delay patterns by cause, route, month, and year — styled with the SNCF Connect brand palette
- **Predictive Model**: Random Forest regression achieving **R² = 0.82**, trained on departure-side features only to avoid data leakage
- **Interactive Dashboard**: Streamlit application for no-code exploration of delay statistics and on-demand delay predictions

---

## Requirements
- Python 3.14+
- pip / virtual environment
- ~200MB disk space (dataset + model)

---

## Quick Start

### Installation

```bash
git clone https://github.com/EpitechBachelorPromo2028/B-DAT-200-MPL-2-1-tardis-1.git tardis
cd tardis

# Create virtual environment
python -m venv .venv
source .venv/bin/activate # macOS / Linux
.venv\Scripts\activate # Windows

# Install dependencies
pip install -r requirements.txt
pip install streamlit # for the dashboard
```

### Run the full

```bash
# Step 1 — Clean the data and generate visualisations
jupyter notebook tardis_eda.ipynb

# Step 2 — Train and export the model
jupyter notebook tardis_model.ipynb

# Step 3 — Launch the dashboard
streamlit run tardis_dashboard.py
```

The dashboard opens at `http://localhost:8501`

---

## Dataset

### Dataset Information
- **Source**: SNCF Open Data - Régularité mensuelle TGV
- **Raw size**: 12,070 rows × 26 columns
- **Cleaned size**: 10,630 rows × 24 columns
- **Granularity**: Monthly, per route (departure → arrival station pair)
- **Time range**: 2018 - 2025

### Key Columns

| Column | Description |
|---|---|
| `Gare de départ` / `Gare d'arrivée` | Departure and arrival station |
| `Service` | National or International |
| `Durée moyenne du trajet` | Average journey duration (min) |
| `Nombre de circulations prévues` | Planned train trips that month |
| `Retard moyen de tous les trains à l'arrivée` | **Target variable** - avg. arrival delay (min) |
| `Prct retard pour cause infrastructure` | % of delays caused by infrastructure issues |
| `Nombre trains en retard > 15/30/60min` | Count of trains delayed beyond each threshold |

### Data Structure

```
.
├── project_dataset.csv # Raw source data
├── cleaned_dataset.csv # Output of tardis_eda.ipynb
├── historical_means.csv 
├── encode_gare.csv
└── le_service.csv
```

---

## Data Cleaning 

The pipeline in `tardis_eda.ipynb` applies 11 documented steps:
```
Raw data
Remove exact duplicates
Auto-detect & convert types
Extract Month & Year from Date
Normalise station names
Drop comment columns
Drop invalid rows
Deep cleaning — logical rules
Impute missing values
Remove negative delay rows
Round floats  
Cleaned dataset 
```

---

## Model Architecture

### Approach

A **Random Forest Regressor** trained to predict `Retard moyen de tous les trains à l'arrivée` (average arrival delay in minutes) using only features known **before the train departs** - ensuring no data leakage.

### Feature Groups

```
Route characteristics
    ├── Departure & arrival station (target encoded)
    ├── Service type (National / International)
    └── Journey duration, planned trips

Departure-side delay signals
    ├── Cancelled trains
    ├── Trains delayed at departure
    └── Average departure delay

Delay threshold counts
    ├── Trains delayed > 15min
    ├── Trains delayed > 30min
    └── Trains delayed > 60min

Delay cause percentages (6 categories)
    └── Infrastructure, traffic, rolling stock etc

Temporal features
    └── Month, Year
```

---

## Results

### Key Findings

**Infrastructure is the #1 delay cause** - ~22% of all delay time, ahead of external causes (~21%) and traffic management (~20%)

**July is consistently the worst month** - summer holiday peak load. May is the most punctual.

**International routes are more delayed** - averaging 10+ min vs. ~6 min for domestic routes

**COVID-19 is visible in the data** - delays dropped sharply in 2020–2021, rebounded from 2022

**Best routes are short Paris-hub connections** — PARIS → REIMS, LE MANS, TOURS all under 3.5 min average delay

---

## Visualisations

### Delay Causes

<img src="figures/prct_retard_cause.png" width="700"/>

> Infrastructure leads all delay causes at 22%, followed by external causes (21.6%) and traffic management (20.6%).

---

### Year-over-Year Trend

<img src="figures/retard_annuel.png" width="700"/>

> Clear COVID-19 dip in 2020–2021. Delays rebounded from 2022 and hit a new high in 2025.

---

### Station Delay Heatmap

<img src="figures/heatmap_retard_date_gare.png" width="700"/>

> The 12 departure stations by average delays. July is the darkest column across almost all stations.

---

### Best & Worst Routes

<img src="figures/top_routes.png" width="750"/>

> International routes (Italy, Spain, Germany) are the most delayed. Short Paris-hub routes are the most punctual.

## Dashboard

The Streamlit dashboard (`tardis_dashboard.py`) provides a no-code interface for end users.

### Demo

<img src="assets/demo.gif" width="700"/>

### Screenshots

**Overview - network-wide statistics**
<img src="assets/screenshot_overview.jpg" width="700"/>

**Route filter - PARIS LYON to ANNECY**
<img src="assets/screenshot_route.jpg" width="700"/>

**Prediction panel - estimated delay for a selected date**
<img src="assets/screenshot_prediction.jpg" width="700"/>

### Features

```
Sidebar filters
    ├── Select arrival station
    └── Select departure station (filtered to valid routes)

KPI cards (update on filter change)
    ├── Total planned trips
    ├── Average arrival delay (min)
    └── Punctuality rate (%)

Charts
    ├── Monthly average delayed trains — line chart
    └── Delay percentage by cause — bar chart

Prediction panel
    ├── Select departure date
    └── Generate predicted arrival delay in minutes

```

---

## Project Structure

```
.
├── project_dataset.csv # Raw SNCF source data
├── cleaned_dataset.csv # Cleaned dataset
├── historical_means.csv
├── encode_gare.csv
├── le_service.csv            
├── model.joblib # Trained prediction model
│
├── tardis_eda.ipynb # Data cleaning + visualisations
├── tardis_model.ipynb # Model training + export
├── tardis_dashboard.py # Streamlit dashboard
│
└── requirements.txt # Python dependencies
```

---

## Technical Stack

| Area | Tools |
|---|---|
| Data manipulation | Python, Pandas, NumPy |
| Visualisation | Matplotlib, Seaborn |
| Machine learning | Scikit-learn |
| Dashboard | Streamlit |
| Model serialisation | Joblib |
| Environment | Jupyter Notebook, VS Code |

---

## Team

This project was completed in **5 days** by three first-year Bachelor Computer Science students (B1) at Epitech. All steps - data cleaning, analysis, modelling, and dashboard development - were designed and implemented by the team.

| Name | Contributions |
|---|---|
| **Leo BELLARD** | Data visualisation, EDA, Streamlit dashboard, documentation |
| **Pornraksa SUKSAWAENG** | Data cleaning, EDA, model integration, documentation |
| **Mathis MONNIN** | Machine learning, model optimisation, documentation |

---

*Built with official SNCF open data - Epitech 2026*