"""
Database initialization script for the Wealth & Asset Portfolio Manager.
Creates all necessary tables for tracking properties, investments, solar data, and loans.
"""

import sqlite3
import os

DB_PATH = "portfolio.db"


def init_database():
    """Initialize the SQLite database with all required tables."""

    # Remove existing database if it exists (for fresh start)
    if os.path.exists(DB_PATH):
        print(f"Removing existing database: {DB_PATH}")
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Table 1: Properties (for Rental Property Manager)
    cursor.execute("""
        CREATE TABLE properties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            property_name TEXT NOT NULL,
            address TEXT NOT NULL,
            property_type TEXT DEFAULT 'Rental',
            purchase_date DATE NOT NULL,
            purchase_price REAL NOT NULL,
            current_value REAL NOT NULL,
            monthly_rent REAL DEFAULT 0,
            monthly_expenses REAL DEFAULT 0,
            status TEXT DEFAULT 'Active',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table 2: Renovations (for Renovation Tracker)
    cursor.execute("""
        CREATE TABLE renovations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            property_id INTEGER NOT NULL,
            renovation_date DATE NOT NULL,
            contractor TEXT,
            description TEXT NOT NULL,
            cost REAL NOT NULL,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (property_id) REFERENCES properties(id) ON DELETE CASCADE
        )
    """)

    # Table 3: Solar Systems (for Green ROI Calculator)
    cursor.execute("""
        CREATE TABLE solar_systems (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            system_name TEXT NOT NULL,
            installation_date DATE NOT NULL,
            system_cost REAL NOT NULL,
            capacity_kw REAL NOT NULL,
            battery_model TEXT,
            status TEXT DEFAULT 'Active',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table 4: Solar Generation Data (monthly tracking)
    cursor.execute("""
        CREATE TABLE solar_generation (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            system_id INTEGER NOT NULL,
            month_year DATE NOT NULL,
            generation_kwh REAL NOT NULL,
            grid_cost_saved REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (system_id) REFERENCES solar_systems(id) ON DELETE CASCADE
        )
    """)

    # Table 5: Private Equity Funds
    cursor.execute("""
        CREATE TABLE pe_funds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fund_name TEXT NOT NULL,
            commitment_date DATE NOT NULL,
            total_commitment REAL NOT NULL,
            called_capital REAL DEFAULT 0,
            category TEXT DEFAULT 'Private Equity',
            status TEXT DEFAULT 'Active',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table 6: Fund Distributions (for IRR calculation)
    cursor.execute("""
        CREATE TABLE fund_distributions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fund_id INTEGER NOT NULL,
            distribution_date DATE NOT NULL,
            amount REAL NOT NULL,
            distribution_type TEXT,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (fund_id) REFERENCES pe_funds(id) ON DELETE CASCADE
        )
    """)

    # Table 7: Loans (for Liability & Refinance Manager)
    cursor.execute("""
        CREATE TABLE loans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            loan_name TEXT NOT NULL,
            property_id INTEGER,
            original_amount REAL NOT NULL,
            current_balance REAL NOT NULL,
            interest_rate REAL NOT NULL,
            loan_type TEXT NOT NULL,
            start_date DATE NOT NULL,
            term_months INTEGER NOT NULL,
            monthly_payment REAL NOT NULL,
            status TEXT DEFAULT 'Active',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (property_id) REFERENCES properties(id) ON DELETE SET NULL
        )
    """)

    # Table 8: Activity Log (for Recent Activity tracking)
    cursor.execute("""
        CREATE TABLE activity_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity_date DATE NOT NULL,
            activity_type TEXT NOT NULL,
            entity_type TEXT NOT NULL,
            entity_id INTEGER,
            description TEXT NOT NULL,
            amount REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

    print(f"Database '{DB_PATH}' initialized successfully!")
    print("Tables created:")
    print("  - properties")
    print("  - renovations")
    print("  - solar_systems")
    print("  - solar_generation")
    print("  - pe_funds")
    print("  - fund_distributions")
    print("  - loans")
    print("  - activity_log")


if __name__ == "__main__":
    init_database()
