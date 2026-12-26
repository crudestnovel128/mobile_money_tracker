import numpy as np
import pandas as pd

def tag_category(desc):
    desc = str(desc).lower()
    if "rolex" in desc or "chapati" in desc or "lunch" in desc or "chicken" in desc:
        return "Food"
    elif "boda" in desc or "taxi" in desc:
        return "Transport"
    elif "data" in desc or "bundle" in desc:
        return "Internet"
    elif "freelance" in desc or "payout" in desc:
        return "Income"
    else:
        return "Other"

def clean_momo_data(df):
    df = df.drop_duplicates(subset=["txn_id"], keep="first").copy()

    df["provider"] = df["provider"].astype(str).str.strip().str.upper()
    df["type"] = df["type"].astype(str).str.strip().str.title()
    df["description"] = df["description"].astype(str).str.strip().str.title()

    df["amount_ugx"] = df["amount_ugx"].astype(str).str.replace(",", "", regex=False)
    df["amount_ugx"] = pd.to_numeric(df["amount_ugx"], errors="coerce")
    df["amount_ugx"] = np.abs(df["amount_ugx"]).fillna(0)

    df["fee_ugx"] = df["fee_ugx"].astype(str).str.replace(",", "", regex=False)
    df["fee_ugx"] = pd.to_numeric(df["fee_ugx"], errors="coerce")
    median_fee = np.nanmedian(df["fee_ugx"].to_numpy())
    df["fee_ugx"] = df["fee_ugx"].fillna(0 if np.isnan(median_fee) else median_fee)

    df["date"] = pd.to_datetime(df["date"], format="mixed", dayfirst=True, errors="coerce")
    df["total_cost"] = np.add(df["amount_ugx"].to_numpy(), df["fee_ugx"].to_numpy())
    df["category"] = df["description"].apply(tag_category)

    return df

def get_summary(df):
    income_array = df[df["type"] == "Income"]["amount_ugx"].to_numpy()
    expense_array = df[df["type"] == "Expense"]["total_cost"].to_numpy()

    total_income = np.sum(income_array)
    total_expenses = np.sum(expense_array)
    net_balance = np.subtract(total_income, total_expenses)

    return total_income, total_expenses, net_balance
