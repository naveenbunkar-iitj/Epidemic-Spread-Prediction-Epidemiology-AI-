# Epidemic Spread Prediction (Epidemiology + AI)

Codecure AI Hackathon submission project for **Indian Institute of Technology, Banaras Hindu University (IIT BHU)**.

## Problem Statement
Predict the spread of infectious diseases and outbreak risk using epidemiological and environmental data.

Teams may focus on:
- Outbreak prediction
- Hotspot detection
- Transmission modeling

## Objectives
This repository is designed to help participants:
- Analyze historical outbreak data
- Build predictive models for case growth
- Integrate demographic or mobility factors
- Visualize predicted outbreak risk

## Recommended Data Sources

### 1) Primary Dataset (Required)
**Johns Hopkins CSSE COVID-19 Time Series Dataset**

- Repository: <https://github.com/CSSEGISandData/COVID-19>
- Example file (global confirmed cases):  
  <https://github.com/CSSEGISandData/COVID-19/blob/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv>

Includes:
- Daily confirmed COVID-19 cases across countries and regions
- Daily death and recovery counts
- Time-series records suitable for forecasting
- Geographic identifiers for regional analysis

Use cases:
- Disease spread modeling
- Forecasting future case counts
- Identifying outbreak patterns across regions

### 2) Secondary Dataset (Optional but Recommended)
**Our World in Data COVID-19 Dataset**

- Repository: <https://github.com/owid/covid-19-data/tree/master/public/data>

Includes:
- Vaccination statistics
- Testing and healthcare indicators
- Hospitalization and mortality data
- Additional epidemiological variables

Use cases:
- Enriching model features
- Cross-country comparative analysis
- Multi-factor epidemiological modeling

### 3) Optional Mobility Dataset
**Google COVID-19 Community Mobility Reports**

- Dataset portal: <https://www.google.com/covid19/mobility/>

Includes:
- Regional mobility trends over time
- Category-wise percentage changes in movement
- Behavioral indicators linked to transmission dynamics

Use cases:
- Incorporating movement patterns into spread prediction
- Modeling mobility–case growth relationships
- Enhancing hotspot/risk modeling

## Expected Deliverables
Teams should submit:
1. GitHub repository
2. Outbreak prediction model
3. Interactive epidemic dashboard
4. Risk map of disease spread

## Suggested Repository Structure
```text
.
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── 03_modeling.ipynb
├── src/
│   ├── data/
│   ├── features/
│   ├── models/
│   └── visualization/
├── dashboard/
├── reports/
│   └── figures/
└── README.md
```

## Recommended Workflow
1. **Data collection and alignment**
   - Download CSSE, OWID, and (optionally) mobility datasets
   - Standardize country/region naming and date formats
2. **Preprocessing**
   - Handle missing values and reporting anomalies
   - Create rolling averages and lag-based trend features
3. **Model development**
   - Baseline: statistical time-series or regression models
   - Advanced: tree-based models, sequence models, or hybrid approaches
4. **Evaluation**
   - Use temporal train/validation splits
   - Track MAE/RMSE/MAPE (for forecasting) and F1/AUC (for risk classes)
5. **Visualization and interpretation**
   - Build an interactive dashboard for trend/risk exploration
   - Generate a region-wise risk map and explain key feature effects

## Judging Orientation
This challenge emphasizes not just code generation but scientific interpretation:
- Biological/epidemiological relevance of selected features
- Analytical rigor and model validation quality
- Clarity and usability of visual outputs
- Actionability of resulting public health insights

## Notes on Generative AI Usage
Generative AI tools may be used for:
- Code acceleration
- Data preprocessing assistance
- Model prototyping

However, success depends on demonstrating meaningful reasoning, reproducibility, and scientifically grounded conclusions.
