import pandas as pd
import numpy as np

def run_metrics(capital):
    df = pd.read_csv("data/strategy_output.csv")

    df["Return"] = df["Close"].pct_change()
    df["Strategy_Return"] = df["Return"] * df["Signal"].shift(1)
    df["Cumulative_Return"] = (1 + df["Strategy_Return"]).cumprod()

    df["Capital"] = capital * df["Cumulative_Return"]

    sharpe = (
        df["Strategy_Return"].mean() /
        df["Strategy_Return"].std()
    ) * np.sqrt(252)

    df.to_csv("data/metrics_output.csv", index=False)
    return round(sharpe, 2)
