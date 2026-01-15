"""
Seed script to populate the database with Jon Chu's actual financial portfolio data.
This reflects the real-world snapshot of properties, investments, solar systems, and loans.
"""

import sqlite3
from datetime import date

DB_PATH = "portfolio.db"


def seed_database():
    """Populate the database with actual portfolio data."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    print("Populating database with Jon's Portfolio data...")

    # --- 1. REAL ESTATE (SF & NC) ---
    # Note: 31st Ave has a massive renovation that adjusts cost basis.
    properties = [
        ("Primary Residence", "2426 24th Ave, San Francisco, CA", "Primary", "2020-01-15", 2100000, 2100000, 0, 0),
        ("SF Rental (31st)", "2583 31st Ave, San Francisco, CA", "Rental", "2018-06-01", 1450000, 1600000, 4500, 800),
        ("NC Rental 1", "231 Wickford Ct, Fayetteville, NC", "Rental", "2019-03-15", 185000, 240000, 1750, 250),
        ("NC Rental 2", "6427 Northfield Ct, Fayetteville, NC", "Rental", "2019-04-20", 145000, 210000, 1600, 220),
        ("NC Rental 3", "7722 Adolphus Dr, Fayetteville, NC", "Rental", "2019-05-10", 130000, 195000, 1500, 200)
    ]

    c.executemany('''INSERT INTO properties
                     (property_name, address, property_type, purchase_date, purchase_price, current_value, monthly_rent, monthly_expenses)
                     VALUES (?,?,?,?,?,?,?,?)''', properties)
    print(f"  ✓ Inserted {len(properties)} properties")

    # Log the major renovation for 31st Ave (Basis adjustment)
    # This $185k project must show up in the "Renovation Tracker" module
    c.execute('''INSERT INTO renovations (property_id, renovation_date, description, cost, contractor, category)
                 VALUES (2, "2025-10-01", "Full Remodel (Floors, HVAC, Paint)", 185000, "Various", "Major Renovation")''')
    print("  ✓ Added $185k renovation for 31st Ave property")

    # --- 2. GREEN ASSETS (Solar) ---
    # System: 7.92 kW (18 Panels) + Tesla Powerwall 3
    c.execute('''INSERT INTO solar_systems (system_name, installation_date, system_cost, capacity_kw, battery_model)
                 VALUES (?, ?, ?, ?, ?)''',
                 ("SF Solar Array", "2025-12-01", 41300, 7.92, "Tesla Powerwall 3"))
    print("  ✓ Added SF Solar Array with Tesla Powerwall 3")

    # --- 3. PRIVATE EQUITY FUNDS ---
    # Tracking "Committed" vs "Called" capital is critical here.
    funds = [
        ("Bonaccord Project Proton", "2023-06-01", 100000, 47272, "Private Equity"),
        ("Lightspeed Opp Fund III", "2023-09-15", 100000, 77840, "Venture Capital"),
        ("Lightspeed Co-Invest I", "2024-02-01", 50000, 13135, "Venture Capital"),
        ("Long Angle (General)", "2024-05-20", 25000, 25000, "Angel")
    ]

    c.executemany('''INSERT INTO pe_funds (fund_name, commitment_date, total_commitment, called_capital, category)
                     VALUES (?,?,?,?,?)''', funds)
    print(f"  ✓ Inserted {len(funds)} private equity funds")

    # Calculate uncalled capital
    total_committed = sum(f[2] for f in funds)
    total_called = sum(f[3] for f in funds)
    uncalled = total_committed - total_called
    print(f"    → Total Committed: ${total_committed:,.0f} | Called: ${total_called:,.0f} | Uncalled: ${uncalled:,.0f}")

    # --- 4. LIABILITIES (Mortgages) ---
    # Includes the 31st Ave HELOC and NC mortgages
    loans = [
        (1, "Primary Mortgage (Refi Pending)", 1250000, 1250000, 5.375, "ARM", "2020-01-15", 360, 6990, "Active"),
        (2, "31st Ave Mortgage", 576110, 576110, 3.5, "Fixed", "2018-06-01", 360, 2588, "Active"),
        (2, "31st Ave HELOC", 110000, 110000, 8.5, "Variable", "2025-10-01", 120, 1421, "Active"),
        (3, "NC Wickford Loan", 128547, 128547, 4.25, "Fixed", "2019-03-15", 360, 632, "Active"),
        (4, "NC Northfield Loan", 105862, 105862, 4.25, "Fixed", "2019-04-20", 360, 521, "Active"),
        (5, "NC Adolphus Loan", 71000, 71000, 4.25, "Fixed", "2019-05-10", 360, 349, "Active")
    ]

    c.executemany('''INSERT INTO loans
                     (property_id, loan_name, original_amount, current_balance, interest_rate, loan_type, start_date, term_months, monthly_payment, status)
                     VALUES (?,?,?,?,?,?,?,?,?,?)''', loans)
    print(f"  ✓ Inserted {len(loans)} loans")

    # Add some activity log entries
    activities = [
        ("2025-12-01", "Installation", "solar_systems", 1, "Installed SF Solar Array with Tesla Powerwall 3", 41300),
        ("2025-10-01", "Renovation", "properties", 2, "Completed $185k renovation on 31st Ave property", 185000),
        ("2025-10-01", "Loan", "loans", 3, "Opened HELOC on 31st Ave property", 110000),
    ]

    c.executemany('''INSERT INTO activity_log (activity_date, activity_type, entity_type, entity_id, description, amount)
                     VALUES (?,?,?,?,?,?)''', activities)
    print(f"  ✓ Added {len(activities)} activity log entries")

    conn.commit()
    conn.close()

    print("\n✅ Database successfully populated with Jon's Portfolio data!")
    print("\nSummary:")
    print(f"  • Properties: {len(properties)} (1 Primary, 4 Rentals)")
    print(f"  • Renovations: 1 major project ($185k)")
    print(f"  • Solar Systems: 1 (7.92 kW + Powerwall 3)")
    print(f"  • PE Funds: {len(funds)} (Uncalled Capital: ${uncalled:,.0f})")
    print(f"  • Loans: {len(loans)} (Total Balance: ${sum(l[3] for l in loans):,.0f})")


if __name__ == "__main__":
    seed_database()
