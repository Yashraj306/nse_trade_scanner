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

        close = stock.loc[i, "Close"]

        sma20 = stock.loc[i, "SMA20"]

        rsi = stock.loc[i, "RSI"]

        if close > sma20 and rsi > 60:

            entry = close

            exit_price = stock.loc[
                i+5,
                "Close"
            ]

            ret = (
                (exit_price - entry)
                /
                entry
            ) * 100

            results.append({

                "Ticker": ticker,

                "Entry": entry,

                "Exit": exit_price,

                "Return": round(ret,2)

            })

backtest = pd.DataFrame(results)

backtest.to_csv(
    "data/processed/backtest_results.csv",
    index=False
)

total = len(backtest)

wins = len(
    backtest[
        backtest["Return"] > 0
    ]
)

losses = total - wins

win_rate = (
    wins / total
) * 100

avg_return = (
    backtest["Return"]
    .mean()
)

print("\nBACKTEST REPORT\n")

print(
    f"Total Trades: {total}"
)

print(
    f"Wins: {wins}"
)

print(
    f"Losses: {losses}"
)

print(
    f"Win Rate: {win_rate:.2f}%"
)

print(
    f"Average Return: {avg_return:.2f}%"
)