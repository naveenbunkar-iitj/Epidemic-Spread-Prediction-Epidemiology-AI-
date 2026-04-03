from fastapi import FastAPI
from model import load_and_train

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Epidemic Prediction API Running"}


@app.get("/forecast")
def forecast():
    data = load_and_train("India")
    return data.to_dict(orient="records")
