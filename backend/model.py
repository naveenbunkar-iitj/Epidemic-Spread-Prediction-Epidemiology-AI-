from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List

import numpy as np
import pandas as pd
from prophet import Prophet
from sklearn.cluster import KMeans


@dataclass
class ForecastResult:
    country: str
    periods: int
    forecast: pd.DataFrame


class EpidemicModelService:
    def __init__(self, csv_path: str | Path) -> None:
        self.csv_path = Path(csv_path)
        self._wide_df = self._load_dataset(self.csv_path)
        self._country_ts = self._prepare_country_time_series(self._wide_df)

    @staticmethod
    def _load_dataset(csv_path: Path) -> pd.DataFrame:
        df = pd.read_csv(csv_path)
        required = {"Country/Region", "Lat", "Long"}
        if not required.issubset(df.columns):
            raise ValueError(f"Dataset missing required columns: {required - set(df.columns)}")
        return df

    @staticmethod
    def _prepare_country_time_series(df: pd.DataFrame) -> pd.DataFrame:
        grouped = df.drop(["Lat", "Long"], axis=1).groupby("Country/Region", as_index=False).sum()
        return grouped

    def list_countries(self) -> List[str]:
        return sorted(self._country_ts["Country/Region"].unique().tolist())

    def country_series(self, country: str) -> pd.DataFrame:
        row = self._country_ts[self._country_ts["Country/Region"] == country]
        if row.empty:
            raise ValueError(f"Country '{country}' not found")
        ts = row.drop(columns=["Country/Region"]).T.reset_index()
        ts.columns = ["ds", "y"]
        ts["ds"] = pd.to_datetime(ts["ds"])
        ts["y"] = pd.to_numeric(ts["y"], errors="coerce").fillna(0)
        return ts

    def forecast_country(self, country: str, periods: int = 30) -> ForecastResult:
        history = self.country_series(country)
        model = Prophet(daily_seasonality=False, weekly_seasonality=True, yearly_seasonality=True)
        model.fit(history)
        future = model.make_future_dataframe(periods=periods)
        forecast = model.predict(future)[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(periods)
        forecast["yhat"] = forecast["yhat"].clip(lower=0)
        return ForecastResult(country=country, periods=periods, forecast=forecast)

    def risk_scores(self, window: int = 7) -> pd.DataFrame:
        records = []
        for country in self.list_countries():
            ts = self.country_series(country)
            if len(ts) < window + 1:
                continue

            y = ts["y"].to_numpy(dtype=float)
            latest = float(y[-1])
            previous = float(max(y[-window - 1], 1))
            growth_rate = max((latest - previous) / previous, 0)
            moving_avg = float(pd.Series(y).diff().tail(window).clip(lower=0).mean())
            deaths_proxy = float(np.sqrt(latest) / max(latest, 1))

            risk_score = (growth_rate * 0.5) + (moving_avg * 0.3) + (deaths_proxy * 0.2)

            records.append(
                {
                    "country": country,
                    "latest_cases": latest,
                    "growth_rate": growth_rate,
                    "moving_avg_spike": moving_avg,
                    "death_rate_proxy": deaths_proxy,
                    "risk_score": risk_score,
                }
            )

        risk_df = pd.DataFrame.from_records(records)
        if risk_df.empty:
            return risk_df

        scaled = risk_df[["growth_rate", "moving_avg_spike", "risk_score"]].fillna(0)
        kmeans = KMeans(n_clusters=min(4, len(risk_df)), random_state=42, n_init="auto")
        risk_df["cluster"] = kmeans.fit_predict(scaled)
        risk_df = risk_df.sort_values("risk_score", ascending=False).reset_index(drop=True)
        return risk_df
