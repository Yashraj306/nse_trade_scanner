import pandas as pd

df = pd.read_csv(
    "data/processed/live_option_chain.csv"
)

total_ce = df["CE_OI"].sum()

total_pe = df["PE_OI"].sum()

pcr = total_pe / total_ce

print(
    f"PCR = {round(pcr,2)}"
)