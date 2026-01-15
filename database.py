"""
Database utility functions for the Wealth & Asset Portfolio Manager.
Provides connection management and common database operations.
"""

import sqlite3
from contextlib import contextmanager
from datetime import datetime

DB_PATH = "portfolio.db"


@contextmanager
def get_db_connection():
    """Context manager for database connections."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Access columns by name
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


def log_activity(activity_date, activity_type, entity_type, entity_id, description, amount=None):
    """Log an activity to the activity log table."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO activity_log (activity_date, activity_type, entity_type, entity_id, description, amount)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (activity_date, activity_type, entity_type, entity_id, description, amount))
        return cursor.lastrowid


def get_net_worth():
    """Calculate total net worth from all assets and liabilities."""
    with get_db_connection() as conn:
        cursor = conn.cursor()

        # Total property value
        cursor.execute("SELECT COALESCE(SUM(current_value), 0) as total FROM properties WHERE status = 'Active'")
        property_value = cursor.fetchone()['total']

        # Total called PE capital (money invested)
        cursor.execute("SELECT COALESCE(SUM(called_capital), 0) as total FROM pe_funds WHERE status = 'Active'")
        pe_value = cursor.fetchone()['total']

        # Total solar system value (depreciated)
        cursor.execute("SELECT COALESCE(SUM(system_cost), 0) as total FROM solar_systems WHERE status = 'Active'")
        solar_value = cursor.fetchone()['total']

        # Total loan balances
        cursor.execute("SELECT COALESCE(SUM(current_balance), 0) as total FROM loans WHERE status = 'Active'")
        loan_balance = cursor.fetchone()['total']

        assets = property_value + pe_value + solar_value
        liabilities = loan_balance
        net_worth = assets - liabilities

        return {
            'assets': assets,
            'liabilities': liabilities,
            'net_worth': net_worth,
            'property_value': property_value,
            'pe_value': pe_value,
            'solar_value': solar_value,
            'loan_balance': loan_balance
        }


def get_recent_activity(limit=10):
    """Get recent activity log entries."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM activity_log
            ORDER BY activity_date DESC, created_at DESC
            LIMIT ?
        """, (limit,))
        return cursor.fetchall()
