"""
Main Streamlit application for the Wealth & Asset Portfolio Manager.
Provides a comprehensive dashboard for tracking complex assets and liabilities.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# Import database utilities
from database import get_db_connection, get_net_worth, get_recent_activity

# Page configuration
st.set_page_config(
    page_title="Wealth & Asset Portfolio Manager",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)


def check_database():
    """Check if database exists and is initialized."""
    if not os.path.exists("portfolio.db"):
        st.error("Database not found! Please run `python init_db.py` to initialize the database.")
        st.stop()


def show_home():
    """Display the home dashboard with net worth summary and recent activity."""
    st.markdown('<div class="main-header">💰 Portfolio Dashboard</div>', unsafe_allow_html=True)

    # Get net worth data
    net_worth_data = get_net_worth()

    # Display key metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Net Worth",
            value=f"${net_worth_data['net_worth']:,.2f}",
            delta=None
        )

    with col2:
        st.metric(
            label="Total Assets",
            value=f"${net_worth_data['assets']:,.2f}",
            delta=None
        )

    with col3:
        st.metric(
            label="Total Liabilities",
            value=f"${net_worth_data['liabilities']:,.2f}",
            delta=None
        )

    with col4:
        debt_ratio = (net_worth_data['liabilities'] / net_worth_data['assets'] * 100) if net_worth_data['assets'] > 0 else 0
        st.metric(
            label="Debt Ratio",
            value=f"{debt_ratio:.1f}%",
            delta=None
        )

    # Asset breakdown
    st.subheader("Asset Breakdown")

    asset_data = {
        'Category': ['Real Estate', 'Private Equity', 'Solar Systems'],
        'Value': [
            net_worth_data['property_value'],
            net_worth_data['pe_value'],
            net_worth_data['solar_value']
        ]
    }

    if sum(asset_data['Value']) > 0:
        fig = px.pie(
            asset_data,
            values='Value',
            names='Category',
            title='Asset Allocation',
            hole=0.4
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No assets recorded yet. Start by adding properties, investments, or solar systems.")

    # Recent activity
    st.subheader("Recent Activity")
    recent_activities = get_recent_activity(10)

    if recent_activities:
        activity_df = pd.DataFrame(recent_activities)
        activity_df = activity_df[['activity_date', 'activity_type', 'description', 'amount']]
        activity_df.columns = ['Date', 'Type', 'Description', 'Amount']
        activity_df['Amount'] = activity_df['Amount'].apply(lambda x: f"${x:,.2f}" if pd.notnull(x) else "-")
        st.dataframe(activity_df, use_container_width=True, hide_index=True)
    else:
        st.info("No recent activity. Your activity will appear here as you add data.")


def show_properties():
    """Display the Rental Property Manager."""
    st.markdown('<div class="main-header">🏠 Rental Property Manager</div>', unsafe_allow_html=True)
    st.info("Property management features coming soon!")


def show_solar():
    """Display the Green ROI Calculator."""
    st.markdown('<div class="main-header">☀️ Green ROI Calculator</div>', unsafe_allow_html=True)
    st.info("Solar ROI tracking features coming soon!")


def show_pe_funds():
    """Display the Private Equity & Fund Tracker."""
    st.markdown('<div class="main-header">📊 Private Equity & Fund Tracker</div>', unsafe_allow_html=True)
    st.info("Private equity tracking features coming soon!")


def show_loans():
    """Display the Liability & Refinance Manager."""
    st.markdown('<div class="main-header">💳 Liability & Refinance Manager</div>', unsafe_allow_html=True)
    st.info("Loan management and refinance calculator coming soon!")


def main():
    """Main application entry point."""
    check_database()

    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Select Module",
        [
            "🏠 Home",
            "🏘️ Rental Properties",
            "☀️ Green ROI",
            "📊 Private Equity",
            "💳 Loans & Refinance"
        ]
    )

    # Display selected page
    if page == "🏠 Home":
        show_home()
    elif page == "🏘️ Rental Properties":
        show_properties()
    elif page == "☀️ Green ROI":
        show_solar()
    elif page == "📊 Private Equity":
        show_pe_funds()
    elif page == "💳 Loans & Refinance":
        show_loans()

    # Footer
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About")
    st.sidebar.info(
        "Wealth & Asset Portfolio Manager - A secure, local financial dashboard for tracking "
        "complex assets including real estate, private equity, and energy investments."
    )


if __name__ == "__main__":
    main()
