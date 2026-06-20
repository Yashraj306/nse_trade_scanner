import pandas as pd

# =====================================
# LOAD TOP OPPORTUNITIES
# =====================================

df = pd.read_csv(
    "data/processed/trade_opportunities.csv"
)

# =====================================
# SELECT TOP 5 STOCKS
# =====================================

top5 = (
    df.sort_values(
        "Score",
        ascending=False
    )
    .head(5)
)

results = []

# =====================================
# CREATE OPTION CHAIN SUMMARY
# =====================================

for _, row in top5.iterrows():

    ticker = row["Ticker"]

    close_price = float(row["Close"])

    # Placeholder values
    # Later replaced with real NSE Option Chain Data

    pcr = 1.00

    support = round(
        close_price * 0.98,
        2
    )

    resistance = round(
        close_price * 1.03,
        2
    )

    max_pain = round(
        close_price / 50
    ) * 50

    oi_signal = "Neutral"

    results.append({

        "Ticker": ticker,

        "SpotPrice": round(
            close_price,
            2
        ),

        "PCR": pcr,

        "Support": support,

        "Resistance": resistance,

        "MaxPain": max_pain,

        "OI_Signal": oi_signal

    })

# =====================================
# SAVE
# =====================================

option_df = pd.DataFrame(results)

option_df.to_csv(
    "data/processed/option_chain_summary.csv",
    index=False
)

# =====================================
# DISPLAY
# =====================================

print("\n")
print("=" * 100)
print("OPTION CHAIN SUMMARY")
print("=" * 100)

print(option_df)

print("\n")
print("=" * 100)
print(
    "Saved -> data/processed/option_chain_summary.csv"
)
print("=" * 100)