import yfinance as yf # type: ignore
import pandas as pd
import os

os.makedirs("data/raw", exist_ok=True)

stocks = pd.read_csv(
    "data/nifty50.csv"
)["Ticker"].tolist()
all_data = []

for stock in stocks:

    try:

        print(f"Downloading {stock}")

        df = yf.Ticker(stock).history(period="1y")

        if df.empty:
            print(f"Skipped {stock}")
            continue

        df.reset_index(inplace=True)

        df["Ticker"] = stock

        df = df[
            ["Date", "Ticker", "Open", "High", "Low", "Close", "Volume"]
        ]

        all_data.append(df)

        print(f"✓ {stock}")

    except Exception as e:

        print(f"Failed {stock}")
        print(e)

print(f"\nTotal Rows: {len(final_df)}")
print("CSV created successfully")