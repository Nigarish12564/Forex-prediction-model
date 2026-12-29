import io

import joblib
import pandas as pd
import streamlit as st

st.title("EUR/USD Next-Rate Forecast (educational)")
st.caption("Rates are US dollars per 1 euro. Not financial advice.")

bundle = joblib.load("forex_model.pkl")
lr, scaler, feature_cols = bundle["lr"], bundle["scaler"], bundle["feature_cols"]

uploaded = st.file_uploader("Upload a CSV with 'date' and 'exchange_rate' columns", type="csv")
pasted = st.text_area("...or paste the CSV text here (include the header line)")

source = uploaded if uploaded is not None else (io.StringIO(pasted) if pasted.strip() else None)
if source is None:
    st.stop()

try:
    df = pd.read_csv(source)
    # Also accept the original Kaggle file with many currencies
    if {"currency", "base_currency"} <= set(df.columns):
        df = df[(df["currency"] == "USD") & (df["base_currency"] == "EUR")]
    usd_df = df[["date", "exchange_rate"]].copy()
    usd_df["date"] = pd.to_datetime(usd_df["date"])
    usd_df["exchange_rate"] = pd.to_numeric(usd_df["exchange_rate"])
except Exception as e:
    st.error(f"Could not read the data: {e}")
    st.stop()

usd_df = usd_df.dropna().drop_duplicates("date").sort_values("date").reset_index(drop=True)
if len(usd_df) < 31:
    st.error(f"Need at least 31 daily rates, got {len(usd_df)}.")
    st.stop()

# Same features as in the training notebook
features_df = usd_df.copy()
for lag in [1, 2, 3, 7, 14, 30]:
    features_df[f"lag_{lag}"] = features_df["exchange_rate"].shift(lag)
for window in [7, 30]:
    shifted = features_df["exchange_rate"].shift(1)
    features_df[f"rolling_mean_{window}"] = shifted.rolling(window).mean()
    features_df[f"rolling_std_{window}"] = shifted.rolling(window).std()

latest = features_df.iloc[[-1]]
prediction = lr.predict(scaler.transform(latest[feature_cols].values))[0]
current = latest["exchange_rate"].iloc[0]

st.subheader(f"Forecast after {latest['date'].iloc[0].date()}")
col1, col2 = st.columns(2)
col1.metric("Linear Regression", f"{prediction:.5f}", f"{prediction - current:+.5f}")
col2.metric("Naive baseline (last rate)", f"{current:.5f}")
st.info("In testing, the naive baseline was slightly more accurate than the model.")
st.line_chart(usd_df.set_index("date")["exchange_rate"])
