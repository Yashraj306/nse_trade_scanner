import pandas as pd
from datetime import datetime

# ==========================================
# LOAD FILES
# ==========================================

final_df = pd.read_csv(
    "data/processed/final_trade_dashboard.csv"
)

trend_df = pd.read_csv(
    "data/processed/trendline_analysis.csv"
)

sector_df = pd.read_csv(
    "data/processed/sector_strength.csv"
)

# ==========================================
# TOP OPPORTUNITY
# ==========================================

top_stock = final_df.sort_values(
    "Confidence",
    ascending=False
).iloc[0]

# ==========================================
# STRONGEST SECTOR
# ==========================================

strongest_sector = sector_df.sort_values(
    "SectorStrength",
    ascending=False
).iloc[0]

# ==========================================
# BREAKOUT STOCKS
# ==========================================

breakouts = trend_df[
    trend_df["Breakout"] == True
]["Ticker"].tolist()

breakout_text = ", ".join(
    breakouts[:10]
)

# ==========================================
# MARKET MOOD
# ==========================================

avg_confidence = final_df[
    "Confidence"
].mean()

if avg_confidence >= 80:

    market_mood = "🚀 STRONG BULLISH"

elif avg_confidence >= 70:

    market_mood = "📈 BULLISH"

elif avg_confidence >= 60:

    market_mood = "⚖️ NEUTRAL"

else:

    market_mood = "📉 BEARISH"

# ==========================================
# SUMMARY
# ==========================================

today = datetime.now().strftime(
    "%d-%m-%Y"
)

summary = f"""
========================================================
                MARKET SUMMARY
========================================================

Date:
{today}

Market Mood:
{market_mood}

Strongest Sector:
{strongest_sector['Sector']}

Sector Strength:
{round(strongest_sector['SectorStrength'],2)}

Top Opportunity:
{top_stock['Ticker']}

Signal:
{top_stock['Signal']}

Confidence:
{round(top_stock['Confidence'],2)}

Best Strike:
{top_stock['BestStrike']}

Risk Reward:
{top_stock['RiskReward']}

Breakout Stocks:
{breakout_text}

========================================================
"""

print(summary)

# ==========================================
# SAVE SUMMARY
# ==========================================

with open(
    "data/processed/market_summary.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write(summary)

print(
    "Saved -> data/processed/market_summary.txt"
)