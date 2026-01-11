import pandas as pd
import matplotlib.pyplot as plt

print("Dashboard starting")

# Load metrics output
df = pd.read_csv("data/metrics_output.csv")

# Convert Date if exists
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"])

# ---------- PRICE & SMA ----------
plt.figure()
plt.plot(df["Close"], label="Close Price")
plt.plot(df["SMA_20"], label="SMA 20")
plt.title("Price vs SMA Strategy")
plt.legend()
plt.show()

# ---------- CUMULATIVE P&L ----------
plt.figure()
plt.plot(df["Cumulative_Return"])
plt.title("Cumulative Strategy P&L")
plt.show()

print("Dashboard displayed successfully")
