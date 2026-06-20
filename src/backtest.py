import pandas as pd

df = pd.read_csv(
    "data/processed/stock_indicators.csv"
)

results = []

for ticker in df["Ticker"].unique():

    stock = df[
        df["Ticker"] == ticker
    ].reset_index(drop=True)

    for i in range(50, len(stock)-5):

        if (
            stock.loc[i,"Close"]
            >
            stock.loc[i,"SMA20"]
        ):

            entry = stock.loc[i,"Close"]

            exit_price = stock.loc[
                i+5,
                "Close"
            ]

            ret = (
                (exit_price-entry)
                /
                entry
            )*100

            results.append(ret)

avg_return = sum(results)/len(results)

print(
    f"Average Return: {avg_return:.2f}%"
)