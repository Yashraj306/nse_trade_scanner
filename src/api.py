from fastapi import FastAPI # type: ignore
import pandas as pd

app = FastAPI()

@app.get("/")
def home():
    return {
        "project": "NSE Trade Scanner",
        "status": "running"
    }

@app.get("/opportunities")
def opportunities():

    df = pd.read_csv(
        "data/processed/trade_opportunities.csv"
    )

    return df.to_dict(
        orient="records"
    )