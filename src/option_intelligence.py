import pandas as pd

# ==========================================
# LOAD FILES
# ==========================================

trade_plan = pd.read_csv(
    "data/processed/trade_plan.csv"
)

strike_data = pd.read_csv(
    "data/processed/strike_recommendations.csv"
)

option_chain = pd.read_csv(
    "data/processed/option_chain_summary.csv"
)

trend_df = pd.read_csv(
    "data/processed/trendline_analysis.csv"
)

# ==========================================
# RENAME COLUMNS
# ==========================================

trade_plan = trade_plan.rename(columns={
    "Confidence": "TechnicalScore",
    "RiskReward": "TradeRR"
})

strike_data = strike_data.rename(columns={
    "RiskReward": "StrikeRR"
})

trend_df = trend_df.rename(columns={
    "Signal": "TrendSignal"
})

# ==========================================
# MERGE
# ==========================================

df = trade_plan.merge(
    strike_data,
    on="Ticker",
    how="left"
)

df = df.merge(
    option_chain,
    on="Ticker",
    how="left"
)

df = df.merge(
    trend_df[
        [
            "Ticker",
            "TrendScore",
            "Breakout",
            "TrendSignal"
        ]
    ],
    on="Ticker",
    how="left"
)

results = []

# ==========================================
# INTELLIGENCE ENGINE
# ==========================================

for _, row in df.iterrows():

    technical_score = float(
        row["TechnicalScore"]
    )

    rr = float(
        row["TradeRR"]
    )

    pcr = float(
        row["PCR"]
    )

    trend_score = float(
        row["TrendScore"]
    )

    oi_signal = str(
        row["OI_Signal"]
    )

    breakout = bool(
        row["Breakout"]
    )

    # ======================================
    # PCR SCORE
    # ======================================

    if pcr >= 1.2:
        pcr_score = 100

    elif pcr >= 1:
        pcr_score = 80

    elif pcr >= 0.8:
        pcr_score = 60

    else:
        pcr_score = 30

    # ======================================
    # OI SCORE
    # ======================================

    oi_map = {

        "Long Buildup": 100,

        "Short Covering": 80,

        "Neutral": 50,

        "Long Unwinding": 30,

        "Short Buildup": 20

    }

    oi_score = oi_map.get(
        oi_signal,
        50
    )

    # ======================================
    # RR SCORE
    # ======================================

    if rr >= 3:
        rr_score = 100

    elif rr >= 2:
        rr_score = 80

    elif rr >= 1:
        rr_score = 60

    else:
        rr_score = 30

    # ======================================
    # FINAL SCORE
    # ======================================

    final_score = round(

        technical_score * 0.30 +

        pcr_score * 0.25 +

        oi_score * 0.15 +

        rr_score * 0.10 +

        trend_score * 0.20

    , 2)

    # ======================================
    # SIGNAL
    # ======================================

    if final_score >= 90:

        signal = "STRONG BUY"

    elif final_score >= 75:

        signal = "BUY"

    elif final_score >= 60:

        signal = "WATCH"

    else:

        signal = "AVOID"

    results.append({

        "Ticker": row["Ticker"],

        "Signal": signal,

        "Confidence": final_score,

        "TechnicalScore": technical_score,

        "TrendScore": trend_score,

        "TrendSignal": row["TrendSignal"],

        "Breakout": breakout,

        "Entry": row["Entry"],

        "StopLoss": row["StopLoss"],

        "Target1": row["Target1"],

        "Target2": row["Target2"],

        "RiskReward": rr,

        "PCR": pcr,

        "OI_Signal": oi_signal,

        "Support": row.get("Support", 0),

        "Resistance": row.get("Resistance", 0),

        "MaxPain": row.get("MaxPain", 0),

        "BestStrike": row["BestStrike"],

        "Strategy": row["Strategy"]

    })

# ==========================================
# SAVE
# ==========================================

final_df = pd.DataFrame(results)

final_df = final_df.sort_values(
    "Confidence",
    ascending=False
)

final_df.to_csv(
    "data/processed/final_trade_dashboard.csv",
    index=False
)

# ==========================================
# DISPLAY
# ==========================================

print("\n")
print("=" * 140)
print("FINAL OPTION INTELLIGENCE DASHBOARD")
print("=" * 140)

print(

    final_df[
        [
            "Ticker",
            "Signal",
            "Confidence",
            "TrendScore",
            "Breakout",
            "PCR",
            "BestStrike"
        ]
    ]

)

print("\n")
print("=" * 140)
print(
    "Saved -> data/processed/final_trade_dashboard.csv"
)
print("=" * 140)