import pandas as pd

# Load Trade Plan

df = pd.read_csv(
    "data/processed/trade_plan.csv"
)

results = []

for _, row in df.iterrows():

    ticker = row["Ticker"]

    signal = row["Signal"]

    spot = float(row["Entry"])

    rr = float(row["RiskReward"])

    # =====================================
    # STRIKE CALCULATION
    # =====================================

    atm = round(spot / 50) * 50

    itm = atm - 50

    otm = atm + 50

    # =====================================
    # STRATEGY SELECTION
    # =====================================

    if signal == "STRONG BUY":

        best_strike = f"{atm} CE"

        strategy = "ATM Call Buy"

    elif signal == "BUY":

        best_strike = f"{itm} CE"

        strategy = "ITM Call Buy"

    else:

        best_strike = f"{otm} CE"

        strategy = "Watch"

    # =====================================
    # OPTION GEEKS SCORE
    # =====================================

    geeks_score = 0

    if rr >= 2:
        geeks_score += 40

    elif rr >= 1:
        geeks_score += 25

    else:
        geeks_score += 10

    confidence = row["Confidence"]

    geeks_score += confidence * 0.6

    geeks_score = round(
        min(100, geeks_score),
        2
    )

    results.append({

        "Ticker": ticker,

        "Signal": signal,

        "SpotPrice": spot,

        "ATM": f"{atm} CE",

        "ITM": f"{itm} CE",

        "OTM": f"{otm} CE",

        "BestStrike": best_strike,

        "Strategy": strategy,

        "RiskReward": rr,

        "Confidence": confidence,

        "OptionGeeksScore": geeks_score

    })

# =====================================
# SAVE
# =====================================

final_df = pd.DataFrame(results)

final_df = final_df.sort_values(
    "OptionGeeksScore",
    ascending=False
)

final_df.to_csv(
    "data/processed/strike_recommendations.csv",
    index=False
)

print("\n")
print("=" * 120)
print("OPTION STRIKE RECOMMENDATIONS")
print("=" * 120)

print(
    final_df[
        [
            "Ticker",
            "Signal",
            "BestStrike",
            "Strategy",
            "RiskReward",
            "OptionGeeksScore"
        ]
    ]
)

print("\nSaved -> data/processed/strike_recommendations.csv")