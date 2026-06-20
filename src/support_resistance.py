import pandas as pd

df = pd.read_csv(
    "data/processed/stock_indicators.csv"
)

results = []

for ticker in df["Ticker"].unique():

    stock = df[df["Ticker"] == ticker]

    latest = stock.iloc[-1]

    support = stock["Low"].tail(20).min()

    resistance = stock["High"].tail(20).max()

    results.append({
        "Ticker": ticker,
        "Close": latest["Close"],
        "Support": round(support,2),
        "Resistance": round(resistance,2)
    })

sr = pd.DataFrame(results)

sr.to_csv(
    "data/processed/support_resistance.csv",
    index=False
)

print(sr.head())