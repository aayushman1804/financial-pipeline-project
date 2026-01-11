import yfinance as yf
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

def run_strategy(ticker, start_date, end_date):
    df = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        interval="1d",
        progress=False
    )

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()
    df = df[["Date", "Close"]]
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    df = df.dropna()

    # Indicators
    df["SMA_20"] = df["Close"].rolling(20).mean()

    # Signals
    df["Signal"] = 0
    df.loc[df["Close"] > df["SMA_20"], "Signal"] = 1
    df.loc[df["Close"] < df["SMA_20"], "Signal"] = -1

    # Trade points
    df["Trade"] = df["Signal"].diff()

    df.to_csv("data/strategy_output.csv", index=False)
