import pandas as pd
from prophet import Prophet


def load_and_train(country: str = "India"):
    df = pd.read_csv("../data/covid.csv")

    df = df.drop(["Lat", "Long"], axis=1)
    df = df.groupby("Country/Region").sum().reset_index()

    data = df[df["Country/Region"] == country].drop("Country/Region", axis=1)
    data = data.T.reset_index()
    data.columns = ["ds", "y"]
    data["ds"] = pd.to_datetime(data["ds"])

    model = Prophet()
    model.fit(data)

    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)

    return forecast[["ds", "yhat"]].tail(30)
