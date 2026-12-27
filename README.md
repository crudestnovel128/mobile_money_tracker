# Mobile Money Tracker (UGX)

**Live App:** [Open Mobile Money Tracker](https://streamlit.app)

A data-cleaning and personal/business finance web application built with **Python**, **Pandas**, **NumPy**, **Matplotlib**, and **Streamlit** to turn messy MTN MoMo and Airtel Money records and SMS receipts into clear daily profit reports.

## How It Helps Businesses & Agents
- **Restaurants, Cafes & Hotels:**
  - **Tracks Daily Sales Instantly:** Separates customer mobile money payments (**Income**) from supplier purchases like food, electricity, and water (**Expenses**).
  - **Catches Hidden Fees:** Automatically adds mobile money charges to every expense so owners see their true daily costs and real profit (**Net Balance**).
  - **Easy Staff Logging:** Staff can paste payment SMS messages or type in expenses on a phone and download a neat CSV report for end-of-day accounting.
- **MTN MoMo & Airtel Money Agents:**
  - **Fast Daily Balancing:** Turns dozens of messy deposit and withdrawal records into one clear summary of cash in, cash out, and transaction fees without calculator mistakes.
  - **Prevents Duplicate Errors:** Automatically removes repeated transaction IDs so agents never count the same customer transaction twice.
  - **Clean Digital Records:** Provides an instant downloadable spreadsheet (`CSV`) to compare against physical cash and float at closing time.

## Technical Features
- **Manual Transaction Entry:** Log daily expenses and income directly from a phone or laptop with clear labels.
- **SMS Receipt Extractor:** Paste raw MTN MoMo or Airtel Money SMS messages to automatically extract the provider, transaction type, UGX amount, and transaction fee.
- **Automated Data Cleaning (`tracker.py`):**
  - Deduplicates repeated transaction IDs and standardizes text casing and mixed date formats.
  - Cleans formatted currency strings (commas, negative values) and imputes missing fees using `NumPy`.
  - Calculates true expense totals (`amount_ugx + fee_ugx`).
- **Smart Auto-Tagging:** Automatically categorizes Ugandan mobile money transactions into **Food**, **Transport**, **Internet & Airtime**, **Bills & Utilities**, **Cash Withdrawal**, and **Income**.

## Project Structure
```text
mobile-money-tracker/
├── app.py                  # Streamlit web application UI
├── tracker.py              # Data cleaning, SMS parsing, auto-tagging, and NumPy calculations
├── momo_transactions.json  # Sample messy UGX dataset for instant testing
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
