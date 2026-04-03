# Epidemic AI Dashboard

## Features
- COVID-19 case prediction
- Time-series forecasting (Prophet)
- Interactive dashboard

## Project Structure

```text
epidemic-ai/
│
├── backend/
│   ├── main.py
│   ├── model.py
│   ├── requirements.txt
│
├── frontend/
│   ├── pages/
│   │   └── index.js
│   ├── package.json
│
├── data/
│   └── covid.csv
│
├── README.md
└── run.sh
```

## Tech Stack
- FastAPI (Backend)
- Next.js (Frontend)
- Prophet (ML Model)

## Data
Download Johns Hopkins CSSE COVID-19 dataset:
- https://github.com/CSSEGISandData/COVID-19
- `csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv`
- Rename it to `data/covid.csv`

## Run

```bash
bash run.sh
```

## API
- `GET /forecast`

Returns a 30-day predicted case count from Prophet.

## Bonus Ideas
1. Multi-country support (`/forecast/{country}`)
2. Risk score API
3. Heatmap using Leaflet.js or Mapbox

## Deployment
- Backend (Render/Railway):
  - Start command: `uvicorn main:app --host 0.0.0.0 --port 10000`
- Frontend (Vercel):
  - Deploy `frontend` and configure API URL
