import streamlit as st
from datetime import date
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter


from strategy import run_strategy
from metrics import run_metrics

st.set_page_config(page_title="Trading Dashboard", layout="wide")
st.title("📊 Financial Trading Dashboard")

# ---------------- INPUTS ----------------
market = st.selectbox("Market", ["US", "India"])

if market == "US":
    instrument = st.selectbox(
        "Instrument",
        ["AAPL", "MSFT", "GOOGL", "EURUSD=X"]
    )
else:
    instrument = st.selectbox(
        "Instrument",
        ["^NSEI (NIFTY)", "^NSEBANK (BANKNIFTY)", "USDINR=X"]
    )

start_date = st.date_input("Start Date", date(2024, 1, 1))
end_date = st.date_input("End Date", date.today())
capital = st.number_input("Capital", value=100000)

run_button = st.button("🚀 Run Strategy")

# ---------------- RUN ----------------
if run_button:
    ticker_map = {
        "^NSEI (NIFTY)": "^NSEI",
        "^NSEBANK (BANKNIFTY)": "^NSEBANK"
    }

    ticker = ticker_map.get(instrument, instrument)

    run_strategy(ticker, start_date, end_date)
    sharpe = run_metrics(capital)

    df = pd.read_csv("data/metrics_output.csv")
    st.session_state["df"] = df

    st.success(f"Done | Sharpe Ratio: {sharpe}")

# ---------------- DASHBOARD ----------------
if "df" in st.session_state:
    df = st.session_state["df"]
    df["Date"] = pd.to_datetime(df["Date"])   # ✅ FIX


    st.subheader("📈 Charts")

    col1, col2 = st.columns(2)

    # PRICE + SIGNALS
    currency = "₹" if market == "India" else "$"

    with col1:
     fig, ax = plt.subplots(figsize=(6, 4))

     ax.plot(df["Date"], df["Close"], label="Price")
     ax.plot(df["Date"], df["SMA_20"], label="SMA 20")

     buys = df[df["Trade"] == 2]
     sells = df[df["Trade"] == -2]

     ax.scatter(buys["Date"], buys["Close"], color="green", marker="^", label="Buy")
     ax.scatter(sells["Date"], sells["Close"], color="red", marker="v", label="Sell")

     # ---- FORMAT DATE ----
     ax.xaxis.set_major_locator(mdates.AutoDateLocator())
     ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
     plt.xticks(rotation=45)

     # ---- FORMAT PRICE ----
     ax.yaxis.set_major_formatter(
        FuncFormatter(lambda x, _: f"{currency}{int(x):,}")
     )

     ax.set_title("Price with Buy / Sell Signals")
     ax.set_xlabel("Date")
     ax.set_ylabel(f"Price ({currency})")
     ax.legend()
     ax.grid(True)

     st.pyplot(fig)


    # CAPITAL CURVE
    with col2:
     fig2, ax2 = plt.subplots(figsize=(6, 4))

     ax2.plot(df["Date"], df["Capital"], label="Capital")

     # ---- FORMAT DATE ----
     ax2.xaxis.set_major_locator(mdates.AutoDateLocator())
     ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
     plt.xticks(rotation=45)

     # ---- FORMAT CAPITAL ----
     ax2.yaxis.set_major_formatter(
        FuncFormatter(lambda x, _: f"{currency}{int(x):,}")
     )

     ax2.set_title("Capital Growth")
     ax2.set_xlabel("Date")
     ax2.set_ylabel(f"Capital Value ({currency})")
     ax2.grid(True)

     st.pyplot(fig2)
   


    # ---------------- TRADE TABLE ----------------
    st.subheader("📋 Trade History")

    trades = df[df["Trade"].isin([2, -2])][
        ["Date", "Close", "Trade"]
    ].copy()

    trades["Action"] = trades["Trade"].map({2: "BUY", -2: "SELL"})
    trades = trades[["Date", "Action", "Close"]]

    st.dataframe(trades, use_container_width=True)
