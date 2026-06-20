import requests
import pandas as pd

symbol = "RELIANCE"

url = (
    f"https://www.nseindia.com/api/option-chain-equities"
    f"?symbol={symbol}"
)

headers = {
    "User-Agent":
    "Mozilla/5.0"
}

session = requests.Session()

session.get(
    "https://www.nseindia.com",
    headers=headers
)

response = session.get(
    url,
    headers=headers
)

data = response.json()

records = data["records"]["data"]

rows = []

for item in records:

    strike = item["strikePrice"]

    ce_oi = 0
    pe_oi = 0

    if "CE" in item:
        ce_oi = item["CE"]["openInterest"]

    if "PE" in item:
        pe_oi = item["PE"]["openInterest"]

    rows.append({

        "Strike": strike,

        "CE_OI": ce_oi,

        "PE_OI": pe_oi

    })

df = pd.DataFrame(rows)

print(df.head())

df.to_csv(
    "data/processed/live_option_chain.csv",
    index=False
)