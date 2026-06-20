import pandas as pd

# ==========================
# LOAD FILES
# ==========================

scanner = pd.read_csv(
    "data/processed/final_trade_dashboard.csv"
)

sector = pd.read_csv(
    "data/sector_mapping.csv"
)

# ==========================
# MERGE
# ==========================

df = scanner.merge(
    sector,
    on="Ticker",
    how="left"
)

# ==========================
# SECTOR SCORE
# ==========================

sector_strength = (

    df.groupby("Sector")

    .agg({

        "Confidence":"mean"

    })

    .reset_index()

)

sector_strength = sector_strength.rename(

    columns={

        "Confidence":"SectorStrength"

    }

)

sector_strength = sector_strength.sort_values(

    "SectorStrength",

    ascending=False

)

# ==========================
# SAVE
# ==========================

sector_strength.to_csv(

    "data/processed/sector_strength.csv",

    index=False

)

print("\nTOP SECTORS\n")

print(sector_strength)