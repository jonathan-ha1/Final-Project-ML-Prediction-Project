import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="S&P 500 Volatility Forecast", layout="wide")
st.title("S&P 500 Volatility Forecast")
st.markdown("Predicts next week's S&P 500 volatility from the VIX and this week's volatility, for a portfolio manager deciding how much stock risk to hold.")

@st.cache_resource
def load():
    return joblib.load("model.pkl"), json.load(open("app_numbers.json"))

model, nums = load()

# Inputs: one control per feature you want the user to change
st.sidebar.header("Scenario")
vix = st.sidebar.slider("VIX weekly average", 9.0, 80.0, 18.0)
rv = st.sidebar.slider("This week's volatility (annualized %)", 1.0, 130.0, 12.0)
# Start from the training medians, then put in what the user chose. The model was trained on logs,
# so the slider values are logged before predicting.
row = {**nums["defaults"], "rv": np.log(rv), "vix": np.log(vix)}
X = pd.DataFrame([row])[nums["columns"]]

pred = model.predict(X)[0]
lo, hi = np.exp(pred + nums["err_lo"]), np.exp(pred + nums["err_hi"])
c1, c2 = st.columns(2)
c1.metric("Predicted volatility next week", f"{np.exp(pred):,.1f}%")
c2.metric(f"{nums['level']:.0%} interval", f"{lo:,.1f}% to {hi:,.1f}%")
st.caption(f"The interval is the middle 90% of the errors the model made on held-out data; on other "
           f"held-out rows it covered {nums['measured_coverage']:.0%}. It shows typical error, not "
           "uncertainty in the model itself.")
st.markdown("**Test error on 2019 to 2026 weeks (RMSE, log scale): 0.498, with a 95% interval of 0.462 to 0.529**")

if np.exp(pred) > 18:
    st.warning("The forecast is above 18%, so the rule says to cut stock exposure.")
else:
    st.success("The forecast is below 18%, so the rule says to keep normal stock exposure.")

# A chart that moves with the inputs: the prediction across the VIX, with the band
grid = np.linspace(9.0, 80.0, 60)
Xg = pd.DataFrame([{**row, "vix": np.log(v)} for v in grid])[nums["columns"]]
pg = model.predict(Xg)
fig, ax = plt.subplots(figsize=(10, 3.2))
ax.fill_between(grid, np.exp(pg + nums["err_lo"]), np.exp(pg + nums["err_hi"]), alpha=0.2)
ax.plot(grid, np.exp(pg))
ax.axvline(vix, ls="--", color="red")
ax.axhline(18, ls=":", color="gray")
ax.text(10, 21, "18% rule", color="gray")
ax.set_xlabel("VIX weekly average")
ax.set_ylabel("Predicted volatility next week (%)")
st.pyplot(fig)
