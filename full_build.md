# Master Build Instructions: "The Jon Chu Portfolio"

**Role:** You are a senior Python developer. I have initialized the app structure. Now, you must build out the **logic and UI for all 4 modules** and populate the database with my specific personal data.

## Step 1: Populate the Database (`seed_data.py`)
Create a file named `seed_data.py` with the following code. This reflects my *actual* financial snapshot.

```python
import sqlite3
from datetime import date

def seed_database():
    conn = sqlite3.connect('finance.db')
    c = conn.cursor()

    # --- 1. REAL ESTATE (SF & NC) ---
    # Note: 31st Ave has a massive renovation that adjusts cost basis.
    properties = [
        ("Primary Residence", "2426 24th Ave, San Francisco, CA", "Primary", 2100000, 2100000),
        ("SF Rental (31st)", "2583 31st Ave, San Francisco, CA", "Rental", 1450000, 1600000),
        ("NC Rental 1", "231 Wickford Ct, Fayetteville, NC", "Rental", 185000, 240000),
        ("NC Rental 2", "6427 Northfield Ct, Fayetteville, NC", "Rental", 145000, 210000),
        ("NC Rental 3", "7722 Adolphus Dr, Fayetteville, NC", "Rental", 130000, 195000)
    ]
    c.executemany('INSERT INTO properties (name, address, type, purchase_price, current_value) VALUES (?,?,?,?,?)', properties)

    # Log the major renovation for 31st Ave (Basis adjustment)
    # This $185k project must show up in the "Renovation Tracker" module
    c.execute('''INSERT INTO renovations (property_id, description, cost, date, contractor)
                 VALUES (2, "Full Remodel (Floors, HVAC, Paint)", 185000, "2025-10-01", "Various")''')

    # --- 2. GREEN ASSETS (Solar) ---
    # System: 7.92 kW (18 Panels) + Tesla Powerwall 3
    c.execute('''INSERT INTO solar_systems (name, install_date, cost_gross, system_size_kw, battery_model)
                 VALUES (?, ?, ?, ?, ?)''',
                 ("SF Solar Array", "2025-12-01", 41300, 7.92, "Tesla Powerwall 3"))

    # --- 3. PRIVATE EQUITY FUNDS ---
    # Tracking "Committed" vs "Called" capital is critical here.
    funds = [
        ("Bonaccord Project Proton", 100000, 47272, "Private Equity"),  # ~$47k called
        ("Lightspeed Opp Fund III", 100000, 77840, "Venture Capital"),  # ~$77k called
        ("Lightspeed Co-Invest I", 50000, 13135, "Venture Capital"),    # ~$13k called
        ("Long Angle (General)", 25000, 25000, "Angel")
    ]
    c.executemany('INSERT INTO pe_funds (name, committed_capital, called_capital, category) VALUES (?,?,?,?)', funds)

    # --- 4. LIABILITIES (Mortgages) ---
    # Includes the 31st Ave HELOC and NC mortgages
    loans = [
        (1, "Primary Mortgage (Refi Pending)", 1250000, 5.375, "ARM"), # Refi target
        (2, "31st Ave Mortgage", 576110, 3.5, "Fixed"),
        (2, "31st Ave HELOC", 110000, 8.5, "Variable"),
        (3, "NC Wickford Loan", 128547, 4.25, "Fixed"),
        (4, "NC Northfield Loan", 105862, 4.25, "Fixed"),
        (5, "NC Adolphus Loan", 71000, 4.25, "Fixed")
    ]
    c.executemany('INSERT INTO loans (property_id, name, balance, interest_rate, type) VALUES (?,?,?,?,?)', loans)

    conn.commit()
    conn.close()
    print("Database populated with Jon's Portfolio data.")

if __name__ == "__main__":
    seed_database()
```

## Step 2: Build the Modules (UI Logic)
Now, write the Streamlit code for these pages:

### A. pages/1_properties.py
- **Renovation Highlight**: Display the "Renovation Adjusted Basis" for 31st Ave. (Purchase Price + Renovation Cost).
- **Visual**: A bar chart comparing Purchase Price vs Current Value.

### B. pages/2_investments.py
- **Liquidity View**: Create a metric card showing "Uncalled Capital" (Total Commitment - Called). This is money I need to keep liquid.
- **Table**: Show the list of funds with a progress bar for % Called.

### C. pages/3_green_energy.py
- **ROI Calculator**: Hardcode a simple calculator: (Monthly Generation kWh * $0.35/kWh) - Monthly Loan Payment.
- **Display**: Show the "Tesla Powerwall 3" status (use a dummy metric for now like "Battery Level: 100%").

### D. pages/4_liabilities.py
- **Refi Checker**: A simple input box: "New Rate". If I type 5.375 (my target), show me the monthly savings on the $1.25M Primary Mortgage.

## Step 3: Execution
1. Run `seed_data.py`.
2. Launch the app.
