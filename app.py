import pandas as pd
import streamlit as st

st.title("Customer Churn and Revenue at Risk")

monthly = pd.read_csv("monthly.csv")
segments = pd.read_csv("segments.csv")
churn = pd.read_csv("churn_predictions.csv")

a, b = st.columns(2)
a.metric("Net revenue", f"£{monthly['revenue'].sum() / 1e6:.1f}M")
b.metric("Estimated 90-day revenue at risk", f"£{churn['at_risk'].sum() / 1e3:,.0f}K")

st.subheader("Net revenue by month")
st.bar_chart(monthly.set_index("month")["revenue"])

st.subheader("Revenue by customer segment")
st.bar_chart(segments.groupby("segment")["monetary"].sum())

st.subheader("Customers to contact first")
n = st.slider("Number of customers", 10, 200, 50)
cols = ["customer_id", "recency", "orders", "net_spend_365d", "churn_prob", "at_risk"]
st.dataframe(churn.sort_values("at_risk", ascending=False)[cols].head(n))
