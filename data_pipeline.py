import yfinance as yf
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

def fetch_data(symbol="AAPL", period="1y"):
    df = yf.download(symbol, period=period)
    df.reset_index(inplace=True)
    return df

def clean_data(df):
    df = df.dropna()
    return df

def store_data(df):
    df.to_csv("data/stock_data.csv", index=False)

if __name__ == "__main__":
    data = fetch_data()
    clean = clean_data(data)
    store_data(clean)
    print("✅ Data pipeline completed")
