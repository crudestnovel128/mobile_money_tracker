from datetime import date
import re
import numpy as np
import pandas as pd

def tag_category(desc):
    desc = str(desc).lower()
    if any(w in desc for w in ["rolex", "chapati", "lunch", "chicken", "chips", "supper", "food", "restaurant", "tea", "sugar"]):
        return "Food"
    elif any(w in desc for w in ["boda", "taxi", "fare", "transport", "safeboda", "fuel", "uber"]):
        return "Transport"
    elif any(w in desc for w in ["data", "bundle", "airtime", "internet", "wakanet", "mbs", "gbs"]):
        return "Internet & Airtime"
    elif any(w in desc for w in ["yaka", "umeme", "nwsc", "water", "electricity", "rent", "tv", "gotv", "dstv"]):
        return "Bills & Utilities"
    elif any(w in desc for w in ["withdraw", "agent", "cash out"]):
        return "Cash Withdrawal"
    elif any(w in desc for w in ["freelance", "payout", "salary", "deposit", "received", "payment"]):
        return "Income"
    else:
        return "Other"

def parse_momo_sms(sms_text, row_number=1):
    text = sms_text.strip()
    lower_text = text.lower()

    # Detect provider
    if "airtel" in lower_text:
        provider = "Airtel Money"
    else:
        provider = "MTN MoMo"

    # Detect Expense vs Income
    if any(w in lower_text for w in ["received", "deposited", "credited", "you have received"]):
        tx_type = "Income"
    else:
        tx_type = "Expense"

    # Extract main UGX amount (e.g., "UGX 15,000" or "15000 UGX")
    amount_match = re.search(r"(?:ugx|ush)\s*([\d,]+)|([\d,]+)\s*(?:ugx|ush)", lower_text)
    if amount_match:
        raw_amt = amount_match.group(1) or amount_match.group(2)
        amount_ugx = float(raw_amt.replace(",", ""))
    else:
        amount_ugx = 0.0

    # Extract Fee (e.g., "Fee: UGX 500" or "charge UGX 300")
    fee_match = re.search(r"(?:fee|charge)[^\d]*([\d,]+)", lower_text)
    fee_ugx = float(fee_match.group(1).replace(",", "")) if fee_match else 0.0

    # Shorten SMS into a clean description
    short_desc = text[:45] + "..." if len(text) > 45 else text

    return {
        "txn_id": f"SMS-{row_number:03d}",
        "date": str(date.today()),
        "provider": provider,
        "description": short_desc,
        "type": tx_type,
        "amount_ugx": amount_ugx,
        "fee_ugx": fee_ugx,
    }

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
