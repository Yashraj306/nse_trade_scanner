import pandas as pd
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("database/market.db")

# Read stock data
df = pd.read_sql(
    "SELECT * FROM stock_data",
    conn
)

conn.close()

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort values
df = df.sort_values(
    ["Ticker", "Date"]
)

# ==========================
# SMA 20
# ==========================
df["SMA20"] = (
    df.groupby("Ticker")["Close"]
      .transform(lambda x: x.rolling(window=20).mean())
)

# ==========================
# SMA 50
# ==========================
df["SMA50"] = (
    df.groupby("Ticker")["Close"]
      .transform(lambda x: x.rolling(window=50).mean())
)

# ==========================
# EMA 20
# ==========================
df["EMA20"] = (
    df.groupby("Ticker")["Close"]
      .transform(lambda x: x.ewm(span=20, adjust=False).mean())
)

# ==========================
# RSI 14
# ==========================

def calculate_rsi(series, period=14):

    delta = series.diff()

    gain = delta.where(delta > 0, 0)

    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(period).mean()

    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return rsi

df["RSI"] = (
    df.groupby("Ticker")["Close"]
      .transform(calculate_rsi)
)

# Save processed file
df.to_csv(
    "data/processed/stock_indicators.csv",
    index=False
)

print("\nIndicators Generated Successfully\n")

print(
    df[
        [
            "Date",
            "Ticker",
            "Close",
            "SMA20",
            "SMA50",
            "EMA20",
            "RSI"
        ]
    ].tail(20)
)