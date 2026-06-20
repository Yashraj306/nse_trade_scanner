import pandas as pd
from datetime import datetime

signals = pd.read_csv(
    "data/processed/final_trade_dashboard.csv"
)

top_trade = signals.sort_values(
    "Confidence",
    ascending=False
).iloc[0]

new_entry = pd.DataFrame([{

    "Date":
    datetime.now().strftime("%Y-%m-%d"),

    "Ticker":
    top_trade["Ticker"],

    "Signal":
    top_trade["Signal"],

    "Entry":
    top_trade["Entry"],

    "StopLoss":
    top_trade["StopLoss"],

    "Target":
    top_trade["Target1"],

    "Status":
    "OPEN",

    "PnL":
    0

}])

try:

    journal = pd.read_csv(
        "data/trade_journal.csv"
    )

    journal = pd.concat(
        [journal, new_entry],
        ignore_index=True
    )

except:

    journal = new_entry

journal.to_csv(
    "data/trade_journal.csv",
    index=False
)

print("Trade added.")