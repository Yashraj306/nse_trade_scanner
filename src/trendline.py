import pandas as pd
import numpy as np

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(
    "data/processed/stock_indicators.csv"
)

results = []

# ==========================================
# TRENDLINE ANALYSIS
# ==========================================

for ticker in df["Ticker"].unique():

    stock = df[
        df["Ticker"] == ticker
    ].tail(50)

    if len(stock) < 20:
        continue

    x = np.arange(len(stock))

    y = stock["Close"].values

    slope, intercept = np.polyfit(
        x,
        y,
        1
    )

    trendline = slope * x + intercept

    current_price = y[-1]

    current_trendline = trendline[-1]

    # ======================================
    # BREAKOUT CHECK
    # ======================================

    breakout = current_price > (
        current_trendline * 1.01
    )

    breakdown = current_price < (
        current_trendline * 0.99
    )

    # ======================================
    # TREND SCORE
    # ======================================

    trend_score = 0

    # Trend Direction

    if slope > 0:
        trend_score += 30

    # Strong Trend

    if slope > 2:
        trend_score += 20

    # Breakout

    if breakout:
        trend_score += 30

    # Price Above Trendline

    if current_price > current_trendline:
        trend_score += 20

    trend_score = min(
        100,
        trend_score
    )

    # ======================================
    # SIGNAL
    # ======================================

    if trend_score >= 80:

        signal = "STRONG BULLISH"

    elif trend_score >= 60:

        signal = "BULLISH"

    elif trend_score >= 40:

        signal = "NEUTRAL"

    else:

        signal = "BEARISH"

    results.append({

        "Ticker": ticker,

        "Slope": round(
            slope,
            2
        ),

        "CurrentPrice": round(
            current_price,
            2
        ),

        "Trendline": round(
            current_trendline,
            2
        ),

        "TrendScore": trend_score,

        "Breakout": breakout,

        "Breakdown": breakdown,

        "Signal": signal

    })

# ==========================================
# SAVE
# ==========================================

trend_df = pd.DataFrame(results)

trend_df = trend_df.sort_values(
    "TrendScore",
    ascending=False
)

trend_df.to_csv(
    "data/processed/trendline_analysis.csv",
    index=False
)

# ==========================================
# DISPLAY
# ==========================================

print("\n")
print("=" * 120)
print("TRENDLINE ANALYSIS")
print("=" * 120)

print(
    trend_df[
        [
            "Ticker",
            "TrendScore",
            "Signal",
            "Breakout"
        ]
    ].head(20)
)

print("\n")
print("=" * 120)
print(
    "Saved -> data/processed/trendline_analysis.csv"
)
print("=" * 120)