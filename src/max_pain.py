import pandas as pd

df = pd.read_csv(
    "data/processed/live_option_chain.csv"
)

df["TotalOI"] = (

    df["CE_OI"]

    +

    df["PE_OI"]

)

max_pain = df.loc[
    df["TotalOI"].idxmax(),
    "Strike"
]

print(
    f"Max Pain = {max_pain}"
)