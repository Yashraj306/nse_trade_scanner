import pandas as pd

df = pd.read_csv(
    "data/processed/final_trade_dashboard.csv"
)

comments = []

for _, row in df.iterrows():

    reasons = []

    if row["TrendScore"] >= 60:
        reasons.append(
            "Strong uptrend detected"
        )

    if row["Breakout"]:
        reasons.append(
            "Trendline breakout detected"
        )

    if row["RiskReward"] >= 2:
        reasons.append(
            "Excellent risk reward setup"
        )

    if row["PCR"] >= 1:
        reasons.append(
            "Bullish option chain sentiment"
        )

    if row["Confidence"] >= 80:
        reasons.append(
            "High confidence trade"
        )

    comments.append({

        "Ticker": row["Ticker"],

        "Signal": row["Signal"],

        "Commentary":
        " | ".join(reasons)

    })

comment_df = pd.DataFrame(
    comments
)

comment_df.to_csv(
    "data/processed/trade_commentary.csv",
    index=False
)

print(comment_df)