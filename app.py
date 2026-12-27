from datetime import date
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from tracker import clean_momo_data, get_summary

st.set_page_config(page_title="Mobile Money Tracker", layout="wide")
st.title("Mobile Money Tracker (UGX)")
st.write("Type in your transaction below and watch the app organize, calculate fees, and chart your spending automatically.")

if "manual_rows" not in st.session_state:
    st.session_state.manual_rows = []

# 1. Main-Screen Transaction Entry Form (Works easily on phones & laptops)
st.subheader("1. Enter Your Transaction")
with st.form("manual_form", clear_on_submit=True):
    c1, c2, c3 = st.columns(3)
    with c1:
        tx_date = st.date_input("Date", value=date.today())
        provider = st.selectbox("Provider", ["MTN MoMo", "Airtel Money"])
    with c2:
        tx_type = st.selectbox("Type", ["Expense", "Income"])
        description = st.text_input("What was it for? (e.g., Yaka, Rolex, Boda, Data)")
    with c3:
        amount_ugx = st.number_input("Amount (UGX)", min_value=0, step=500)
        fee_ugx = st.number_input("Mobile Money Fee (UGX)", min_value=0, step=100)

    submitted = st.form_submit_button("Add Transaction & Run Magic")

    if submitted:
        if description.strip() == "" or amount_ugx <= 0:
            st.warning("Please enter a description and an amount greater than 0.")
        else:
            new_row = {
                "txn_id": f"TXN-{len(st.session_state.manual_rows) + 1:03d}",
                "date": str(tx_date),
                "provider": provider,
                "description": description,
                "type": tx_type,
                "amount_ugx": amount_ugx,
                "fee_ugx": fee_ugx,
            }
            st.session_state.manual_rows.append(new_row)
            st.success(f"Added '{description}' ({amount_ugx:,.0f} UGX)!")

# 2. Optional Demo / File Upload inside an expandable box so the screen stays clean
with st.expander("Optional: Load Demo Data or Upload a Statement (.csv / .json)"):
    use_demo = st.checkbox("Load Sample Demo Transactions", value=False)
    uploaded_file = st.file_uploader("Upload transactions (.json or .csv)", type=["json", "csv"])

columns = ["txn_id", "date", "provider", "description", "type", "amount_ugx", "fee_ugx"]
frames = []

if use_demo:
    frames.append(pd.read_json("momo_transactions.json"))
if uploaded_file is not None:
    if uploaded_file.name.endswith(".json"):
        frames.append(pd.read_json(uploaded_file))
    else:
        frames.append(pd.read_csv(uploaded_file))
if len(st.session_state.manual_rows) > 0:
    frames.append(pd.DataFrame(st.session_state.manual_rows))

if len(frames) == 0:
    clean_df = pd.DataFrame(columns=columns + ["total_cost", "category"])
    total_income, total_expenses, net_balance = 0.0, 0.0, 0.0
else:
    raw_df = pd.concat(frames, ignore_index=True)
    clean_df = clean_momo_data(raw_df)
    total_income, total_expenses, net_balance = get_summary(clean_df)

# 3. Live Summary Cards
st.subheader("2. Your Financial Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Total Income (UGX)", f"{total_income:,.0f}")
col2.metric("Total Expenses + Fees (UGX)", f"{total_expenses:,.0f}")
col3.metric("Net Balance (UGX)", f"{net_balance:,.0f}")

# 4. Live Category Chart & Clean Table
if not clean_df.empty:
    expense_df = clean_df[clean_df["type"] == "Expense"]
    if not expense_df.empty:
        st.subheader("3. Where Your Money Went")
        category_totals = expense_df.groupby("category")["total_cost"].sum()
        fig, ax = plt.subplots()
        ax.bar(category_totals.index, category_totals.values, color="#2E86C1")
        ax.set_ylabel("Total Cost (UGX)")
        ax.set_title("Expenses by Category")
        st.pyplot(fig)

    st.subheader("4. Organized Transaction History")
    st.dataframe(clean_df, use_container_width=True)

    csv_data = clean_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download My Report (CSV)", csv_data, "my_momo_report.csv", "text/csv")
