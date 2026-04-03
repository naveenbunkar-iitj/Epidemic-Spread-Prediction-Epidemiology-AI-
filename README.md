# Epidemic AI — Outbreak Prediction & Hotspot Intelligence

This project provides a hackathon-ready AI stack for:
- Outbreak prediction model
- Case growth forecasting
- Risk/hotspot detection
- Interactive dashboard
- Disease spread visualization

## 1) Problem Statement
Public-health teams need **early warning signals** to detect where cases are likely to surge and why. This project predicts short-term case growth (7–30 days), scores regional risk, and surfaces hotspots in an explainable dashboard.

## 2) Dataset Understanding
Expected dataset format (time-series wide format):

| Country/Region | Lat | Long | Day1 | Day2 | Day3 | ... |
|---|---:|---:|---:|---:|---:|---:|
| India | ... | ... | 0 | 1 | 5 | ... |

Current demo data is in `data/covid_data.csv`.

## 3) System Architecture
```text
Data Ingestion (CSV / GitHub)
        ↓
Preprocessing (clean + reshape)
        ↓
Feature Engineering
        ↓
ML Models (Forecast + Risk)
        ↓
API (FastAPI)
        ↓
Frontend Dashboard (Next.js)
```

## 4) Core Features

### A. Time-Series Forecasting
- Predicts future cases for the next 7–60 days (`/forecast/{country}?days=30`).
- Model: **Prophet**.

### B. Hotspot Detection
- Growth-rate-based risk ranking with moving average spike signal.
- **KMeans clustering** for risk segmentation (`/hotspots`, `/risk-map`).

### C. Risk Score Formula
```text
Risk Score =
  (Growth Rate × 0.5) +
  (Active Cases Spike × 0.3) +
  (Death Rate Proxy × 0.2)
```

### D. Dashboard Views
- Line chart for forecasted cases
- Top hotspot table (risk score, growth rate, cluster)
- Map-ready endpoint with country coordinates and risk score

## 5) Project Structure
```text
epidemic-ai/
├── backend/
│   ├── main.py
│   ├── model.py
│   └── requirements.txt
├── frontend/
│   ├── pages/
│   ├── components/
│   ├── styles.css
│   └── package.json
├── data/
│   └── covid_data.csv
├── notebooks/
│   └── analysis.ipynb
└── README.md
```

## 6) Backend Setup (FastAPI + ML)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

API examples:
- `GET /health`
- `GET /countries`
- `GET /forecast/India?days=30`
- `GET /hotspots?limit=10`
- `GET /risk-map`

## 7) Frontend Setup (Next.js)
```bash
cd frontend
npm install
npm run dev
```

Set backend URL if needed:
```bash
export NEXT_PUBLIC_API_BASE=http://127.0.0.1:8000
```

## 8) Advanced Extensions (Winning Edge)
- Mobility integration (Google Mobility)
- Multi-factor model: vaccination, testing rate, population density
- AI insights generation (e.g., mobility-driven trend explanation)

## 9) Demo Notes
- For live demo: run backend + frontend together.
- Add screenshots and a short demo video before submission.

## 10) Judging Tips Checklist
- Clean UI and easy story flow
- Forecast quality + uncertainty bands
- Explainability of risk score and trend drivers
- Actionable insights, not just charts
