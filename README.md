# Mobile Money Tracker (UGX)

A data-cleaning and personal finance web application built with **Python**, **Pandas**, **NumPy**, **Matplotlib**, and **Streamlit** to turn messy MTN MoMo and Airtel Money records into clear spending insights.

## Features
- **Manual Transaction Entry:** Log daily expenses and income directly from a phone or laptop with clear labels.
- **SMS Receipt Extractor:** Paste raw MTN MoMo or Airtel Money SMS messages to automatically extract the provider, transaction type, UGX amount, and transaction fee.
- **Automated Data Cleaning (`tracker.py`):**
  - Deduplicates repeated transaction IDs.
  - Standardizes provider names, text casing, and mixed date formats.
  - Cleans formatted currency strings (commas, negative values) and imputes missing fees using `NumPy`.
  - Calculates true expense totals (`amount_ugx + fee_ugx`).
- **Smart Auto-Tagging:** Automatically categorizes Ugandan mobile money transactions into **Food**, **Transport**, **Internet & Airtime**, **Bills & Utilities**, **Cash Withdrawal**, and **Income**.
- **Visual Insights & Export:** Displays real-time summary cards, a category breakdown bar chart, and one-click CSV report downloads.

## Project Structure
```text
mobile-money-tracker/
├── app.py                  # Streamlit web application UI
├── tracker.py              # Data cleaning, SMS parsing, auto-tagging, and NumPy calculations
├── momo_transactions.json  # Sample messy UGX dataset for instant testing
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
