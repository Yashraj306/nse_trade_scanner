import pandas as pd

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(
    "data/processed/stock_indicators.csv"
)

df["Date"] = pd.to_datetime(df["Date"])

# ==========================================
# CALCULATE EXTRA FEATURES
# ==========================================

# 20 Day High
df["High20"] = (
    df.groupby("Ticker")["High"]
      .transform(lambda x: x.rolling(20).max())
)

# 20 Day Average Volume
df["AvgVolume20"] = (
    df.groupby("Ticker")["Volume"]
      .transform(lambda x: x.rolling(20).mean())
)

# Volume Ratio
df["VolumeRatio"] = (
    df["Volume"] /
    df["AvgVolume20"]
)

# ==========================================
# LATEST DATA ONLY
# ==========================================

latest = (
    df.sort_values("Date")
      .groupby("Ticker")
      .tail(1)
      .copy()
)

# ==========================================
# SIGNAL FLAGS
# ==========================================

# Momentum Signal
latest["Momentum"] = (
    (latest["Close"] > latest["SMA20"])
    &
    (latest["Close"] > latest["EMA20"])
    &
    (latest["RSI"] > 55)
)

# Breakout Signal
latest["Breakout"] = (
    latest["Close"] >= latest["High20"] * 0.99
)

# Volume Signal
latest["HighVolume"] = (
    latest["VolumeRatio"] > 1.5
)

# ==========================================
# SCORE CALCULATION
# ==========================================

latest["Score"] = 0

latest.loc[
    latest["Momentum"],
    "Score"
] += 30

latest.loc[
    latest["Breakout"],
    "Score"
] += 40

latest.loc[
    latest["HighVolume"],
    "Score"
] += 30

latest["Score"] += (
    latest["RSI"] / 10
)

# ==========================================
# FINAL OPPORTUNITIES
# ==========================================

opportunities = latest[
    latest["Score"] >= 40
]

opportunities = opportunities.sort_values(
    "Score",
    ascending=False
)

# ==========================================
# DISPLAY RESULTS
# ==========================================

print("\n" + "=" * 80)
print("NSE TRADE OPPORTUNITY SCANNER")
print("=" * 80)

if len(opportunities) == 0:

    print("\nNo Trade Opportunities Found Today")

else:

    print(
        opportunities[
            [
                "Ticker",
                "Close",
                "RSI",
                "VolumeRatio",
                "Score"
            ]
        ]
    )

# ==========================================
# SAVE RESULTS
# ==========================================

opportunities.to_csv(
    "data/processed/trade_opportunities.csv",
    index=False
)

print("\n")
print("=" * 80)
print(
    f"Total Opportunities Found : {len(opportunities)}"
)
print(
    "Results Saved To: data/processed/trade_opportunities.csv"
)
print("=" * 80)