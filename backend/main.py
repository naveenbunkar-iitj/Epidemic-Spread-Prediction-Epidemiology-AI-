from pathlib import Path

from fastapi import FastAPI, HTTPException, Query

from model import EpidemicModelService

app = FastAPI(title="Epidemic Spread Prediction API", version="1.0.0")

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "covid_data.csv"
service = EpidemicModelService(DATA_FILE)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "dataset": str(DATA_FILE.name)}


@app.get("/countries")
def countries() -> dict:
    return {"countries": service.list_countries()}


@app.get("/forecast/{country}")
def forecast(country: str, days: int = Query(default=30, ge=7, le=60)) -> dict:
    try:
        result = service.forecast_country(country=country, periods=days)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    payload = result.forecast.copy()
    payload["ds"] = payload["ds"].dt.strftime("%Y-%m-%d")
    return {
        "country": result.country,
        "days": result.periods,
        "forecast": payload.to_dict(orient="records"),
    }


@app.get("/hotspots")
def hotspots(limit: int = Query(default=10, ge=3, le=30)) -> dict:
    risk = service.risk_scores()
    if risk.empty:
        return {"hotspots": []}
    return {"hotspots": risk.head(limit).to_dict(orient="records")}


@app.get("/risk-map")
def risk_map() -> dict:
    risk = service.risk_scores()
    if risk.empty:
        return {"data": []}
    enriched = risk.merge(
        service._wide_df[["Country/Region", "Lat", "Long"]].drop_duplicates(subset=["Country/Region"]),
        left_on="country",
        right_on="Country/Region",
        how="left",
    )
    return {
        "data": enriched[["country", "risk_score", "cluster", "Lat", "Long"]]
        .fillna(0)
        .to_dict(orient="records")
    }
