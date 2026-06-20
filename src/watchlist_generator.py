import pandas as pd

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(
    "data/processed/final_trade_dashboard.csv"
)

# ==========================================
# WATCHLIST RULES
# ==========================================

watchlist = df[

    (df["Confidence"] >= 75)

    &

    (df["Breakout"] == True)

].copy()

# ==========================================
# SORT
# ==========================================

watchlist = watchlist.sort_values(

    "Confidence",

    ascending=False

)

# ==========================================
# SAVE
# ==========================================

watchlist.to_csv(

    "data/processed/watchlist.csv",

    index=False

)

# ==========================================
# DISPLAY
# ==========================================

print("\n")
print("=" * 100)
print("TODAY'S WATCHLIST")
print("=" * 100)

print(

    watchlist[

        [

            "Ticker",
            "Signal",
            "Confidence",
            "Entry",
            "Target1",
            "BestStrike"

        ]

    ]

)

print("\n")
print("=" * 100)
print(
    f"Total Stocks: {len(watchlist)}"
)
print("=" * 100)