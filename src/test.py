import yfinance as yf

df = yf.download(
    "RELIANCE.NS",
    period="1y",
    progress=False
)

print(df.head())
print(df.columns)