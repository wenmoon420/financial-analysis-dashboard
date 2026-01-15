"""
Green ROI Calculator Module
Displays solar system performance and ROI calculations.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database import get_db_connection
from datetime import datetime

st.set_page_config(page_title="Green ROI", page_icon="☀️", layout="wide")

st.markdown('<div style="font-size: 2.5rem; font-weight: bold; color: #1f77b4;">☀️ Green ROI Calculator</div>', unsafe_allow_html=True)

# Get solar systems data
with get_db_connection() as conn:
    solar_df = pd.read_sql_query("SELECT * FROM solar_systems WHERE status = 'Active'", conn)
    generation_df = pd.read_sql_query("SELECT * FROM solar_generation", conn)

if not solar_df.empty:
    solar_system = solar_df.iloc[0]

    # System Overview
    st.subheader("☀️ Solar System Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("System Name", solar_system['system_name'])

    with col2:
        st.metric("System Size", f"{solar_system['capacity_kw']:.2f} kW")

    with col3:
        st.metric("Installation Cost", f"${solar_system['system_cost']:,.0f}")

    with col4:
        install_date = datetime.strptime(solar_system['installation_date'], '%Y-%m-%d')
        days_active = (datetime.now() - install_date).days
        st.metric("Days Active", days_active)

    # Battery Status
    if solar_system['battery_model']:
        st.markdown("---")
        st.subheader("🔋 Battery Storage")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Battery Model", solar_system['battery_model'])

        with col2:
            # Dummy metric for battery level (as specified in requirements)
            st.metric("Battery Level", "100%", delta="Fully Charged")

        with col3:
            # Estimated capacity for Tesla Powerwall 3
            st.metric("Storage Capacity", "13.5 kWh")

    st.markdown("---")

    # ROI Calculator
    st.subheader("💰 ROI Calculator")

    st.info("💡 **Calculate your monthly solar ROI based on generation and financing costs.**")

    col1, col2 = st.columns(2)

    with col1:
        # Input: Monthly generation
        monthly_kwh = st.number_input(
            "Monthly Generation (kWh)",
            min_value=0.0,
            max_value=2000.0,
            value=600.0,
            step=50.0,
            help="Average monthly solar generation in kilowatt-hours"
        )

        # Input: Rate per kWh
        rate_per_kwh = st.number_input(
            "Grid Rate ($/kWh)",
            min_value=0.0,
            max_value=1.0,
            value=0.35,
            step=0.01,
            help="Your local electricity rate per kWh"
        )

        # Calculate monthly savings
        monthly_savings = monthly_kwh * rate_per_kwh

    with col2:
        # Input: Monthly loan payment (if financed)
        monthly_payment = st.number_input(
            "Monthly Loan Payment ($)",
            min_value=0.0,
            max_value=5000.0,
            value=250.0,
            step=10.0,
            help="Monthly payment if you financed the solar system"
        )

        # Calculate net monthly benefit
        net_monthly_roi = monthly_savings - monthly_payment

    # Display ROI Results
    st.markdown("---")
    st.subheader("📊 Monthly ROI Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Monthly Generation", f"{monthly_kwh:.0f} kWh")

    with col2:
        st.metric("Grid Cost Saved", f"${monthly_savings:.2f}")

    with col3:
        st.metric("Loan Payment", f"${monthly_payment:.2f}")

    with col4:
        delta_color = "normal" if net_monthly_roi > 0 else "inverse"
        st.metric(
            "Net Monthly Benefit",
            f"${net_monthly_roi:.2f}",
            delta="Positive ROI" if net_monthly_roi > 0 else "Negative ROI",
            delta_color=delta_color
        )

    # Annual projections
    st.markdown("---")
    st.subheader("📈 Annual Projections")

    annual_generation = monthly_kwh * 12
    annual_savings = monthly_savings * 12
    annual_payments = monthly_payment * 12
    annual_net_roi = net_monthly_roi * 12

    # System payback period
    if net_monthly_roi > 0:
        months_to_payback = solar_system['system_cost'] / net_monthly_roi
        years_to_payback = months_to_payback / 12
    else:
        years_to_payback = float('inf')

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Annual Generation", f"{annual_generation:,.0f} kWh")
        st.metric("Annual Grid Savings", f"${annual_savings:,.2f}")

    with col2:
        st.metric("Annual Loan Payments", f"${annual_payments:,.2f}")
        st.metric("Annual Net Benefit", f"${annual_net_roi:,.2f}")

    with col3:
        st.metric("System Cost", f"${solar_system['system_cost']:,.0f}")
        if years_to_payback != float('inf'):
            st.metric("Payback Period", f"{years_to_payback:.1f} years")
        else:
            st.metric("Payback Period", "N/A")

    # Visualization: Monthly breakdown
    st.markdown("---")
    st.subheader("📊 Monthly Cost vs. Savings")

    # Create comparison chart
    fig = go.Figure()

    categories = ['Grid Cost Saved', 'Loan Payment', 'Net Benefit']
    values = [monthly_savings, monthly_payment, net_monthly_roi]
    colors = ['green', 'red', 'blue' if net_monthly_roi > 0 else 'orange']

    fig.add_trace(go.Bar(
        x=categories,
        y=values,
        marker_color=colors,
        text=[f"${v:.2f}" for v in values],
        textposition='outside'
    ))

    fig.update_layout(
        title='Monthly Solar Economics',
        yaxis_title='Amount ($)',
        height=400,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

    # 25-year projection
    st.markdown("---")
    st.subheader("📅 25-Year Lifetime Value")

    st.info("Solar panels typically have a 25-year warranty. Here's the projected lifetime value:")

    years = 25
    lifetime_savings = annual_savings * years
    lifetime_payments = annual_payments * years
    lifetime_net = annual_net_roi * years

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Grid Savings", f"${lifetime_savings:,.0f}")

    with col2:
        st.metric("Total Loan Payments", f"${lifetime_payments:,.0f}")

    with col3:
        st.metric("Net Lifetime Value", f"${lifetime_net:,.0f}")

    with col4:
        roi_percentage = (lifetime_net / solar_system['system_cost'] * 100) if solar_system['system_cost'] > 0 else 0
        st.metric("Total ROI", f"{roi_percentage:.0f}%")

else:
    st.info("No solar systems found. Add a solar system to start tracking ROI.")

# Footer
st.markdown("---")
st.caption("💡 **Tip:** Adjust the monthly generation and loan payment to see how different scenarios affect your ROI. The calculator assumes consistent monthly generation.")
