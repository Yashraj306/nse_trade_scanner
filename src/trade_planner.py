import pandas as pd

# Load scanner output
df = pd.read_csv(
    "data/processed/trade_opportunities.csv"
)

# Top 5 stocks
top5 = df.sort_values(
    "Score",
    ascending=False
).head(5)

results = []

for _, row in top5.iterrows():

    entry = row["Close"]

    support = entry * 0.98
    resistance = entry * 1.03

    target1 = resistance
    target2 = entry * 1.05

    stoploss = support

    risk = entry - stoploss
    reward = target1 - entry

    rr = round(
        reward / risk,
        2
    )

    signal = "BUY"

    confidence = min(
        100,
        round(row["Score"])
    )

    results.append({
        "Ticker": row["Ticker"],
        "Signal": signal,
        "Entry": round(entry, 2),
        "StopLoss": round(stoploss, 2),
        "Target1": round(target1, 2),
        "Target2": round(target2, 2),
        "RiskReward": rr,
        "Confidence": confidence
    })

trade_df = pd.DataFrame(results)

trade_df.to_csv(
    "data/processed/trade_plan.csv",
    index=False
)

print(trade_df)