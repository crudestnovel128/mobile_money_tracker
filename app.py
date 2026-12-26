import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from tracker import clean_momo_data, get_summary

st.set_page_config(page_title="Mobile Money Tracker", layout="wide")
st.title("Mobile Money Tracker (UGX)")
st.write("Upload your Mobile Money CSV or JSON file, or use the sample dataset.")

uploaded_file = st.file_uploader("Upload transactions (.json or .csv)", type=["json", "csv"])

if uploaded_file is not None:
    if uploaded_file.name.endswith(".json"):
        raw_df = pd.read_json(uploaded_file)
    else:
        raw_df = pd.read_csv(uploaded_file)
else:
    st.info("Showing sample data from momo_transactions.json")
    raw_df = pd.read_json("momo_transactions.json")

clean_df = clean_momo_data(raw_df)
total_income, total_expenses, net_balance = get_summary(clean_df)

col1, col2, col3 = st.columns(3)
col1.metric("Total Income (UGX)", f"{total_income:,.0f}")
col2.metric("Total Expenses (UGX)", f"{total_expenses:,.0f}")
col3.metric("Net Balance (UGX)", f"{net_balance:,.0f}")

st.subheader("Spending by Category")
expense_df = clean_df[clean_df["type"] == "Expense"]
category_totals = expense_df.groupby("category")["total_cost"].sum()

fig, ax = plt.subplots()
ax.bar(category_totals.index, category_totals.values, color="#2E86C1")
ax.set_ylabel("Amount (UGX)")
ax.set_title("Expenses by Category")
st.pyplot(fig)

st.subheader("Cleaned Transactions")
st.dataframe(clean_df, use_container_width=True)

csv_data = clean_df.to_csv(index=False).encode("utf-8")
st.download_button("Download Cleaned CSV", csv_data, "clean_momo_report.csv", "text/csv")
