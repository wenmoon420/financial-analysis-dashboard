"""
Rental Property Manager Module
Displays property portfolio with renovation tracking and value analysis.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database import get_db_connection

st.set_page_config(page_title="Rental Properties", page_icon="🏘️", layout="wide")

st.markdown('<div style="font-size: 2.5rem; font-weight: bold; color: #1f77b4;">🏘️ Rental Property Manager</div>', unsafe_allow_html=True)

# Get properties data
with get_db_connection() as conn:
    properties_df = pd.read_sql_query("SELECT * FROM properties ORDER BY property_type, property_name", conn)
    renovations_df = pd.read_sql_query("SELECT * FROM renovations", conn)

# Summary metrics
col1, col2, col3, col4 = st.columns(4)

total_properties = len(properties_df)
total_value = properties_df['current_value'].sum()
total_cost_basis = properties_df['purchase_price'].sum()
total_equity = total_value - total_cost_basis
monthly_rent = properties_df['monthly_rent'].sum()

with col1:
    st.metric("Total Properties", total_properties)

with col2:
    st.metric("Total Value", f"${total_value:,.0f}")

with col3:
    st.metric("Total Equity Gain", f"${total_equity:,.0f}", delta=f"{(total_equity/total_cost_basis*100):.1f}%")

with col4:
    st.metric("Monthly Rent Income", f"${monthly_rent:,.0f}")

st.markdown("---")

# Property details with renovation-adjusted basis
st.subheader("Property Portfolio")

# Add renovation costs to properties
property_details = []
for _, prop in properties_df.iterrows():
    # Get renovation costs for this property
    reno_cost = renovations_df[renovations_df['property_id'] == prop['id']]['cost'].sum()
    adjusted_basis = prop['purchase_price'] + reno_cost

    property_details.append({
        'Property': prop['property_name'],
        'Address': prop['address'],
        'Type': prop['property_type'],
        'Purchase Price': f"${prop['purchase_price']:,.0f}",
        'Renovations': f"${reno_cost:,.0f}" if reno_cost > 0 else "-",
        'Adjusted Basis': f"${adjusted_basis:,.0f}",
        'Current Value': f"${prop['current_value']:,.0f}",
        'Equity': f"${(prop['current_value'] - adjusted_basis):,.0f}",
        'Monthly Rent': f"${prop['monthly_rent']:,.0f}" if prop['monthly_rent'] > 0 else "-",
        'Cash Flow': f"${(prop['monthly_rent'] - prop['monthly_expenses']):,.0f}" if prop['monthly_rent'] > 0 else "-"
    })

property_df = pd.DataFrame(property_details)
st.dataframe(property_df, use_container_width=True, hide_index=True)

# Highlight 31st Ave Renovation
st.markdown("---")
st.subheader("🔨 Renovation Highlight: 31st Ave Property")

# Find the 31st Ave property
sf_rental = properties_df[properties_df['property_name'] == 'SF Rental (31st)'].iloc[0]
sf_rental_reno = renovations_df[renovations_df['property_id'] == sf_rental['id']]

if not sf_rental_reno.empty:
    reno_cost = sf_rental_reno['cost'].sum()

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Purchase Price", f"${sf_rental['purchase_price']:,.0f}")
    with col2:
        st.metric("Renovation Cost", f"${reno_cost:,.0f}")
    with col3:
        st.metric("Adjusted Basis", f"${(sf_rental['purchase_price'] + reno_cost):,.0f}")
    with col4:
        st.metric("Current Value", f"${sf_rental['current_value']:,.0f}")

    # Display renovation details
    st.info(f"**Renovation:** {sf_rental_reno.iloc[0]['description']} - Completed {sf_rental_reno.iloc[0]['renovation_date']}")

st.markdown("---")

# Visualization: Purchase Price vs Current Value
st.subheader("📊 Property Value Analysis")

# Prepare data for chart
chart_data = []
for _, prop in properties_df.iterrows():
    reno_cost = renovations_df[renovations_df['property_id'] == prop['id']]['cost'].sum()
    chart_data.append({
        'Property': prop['property_name'],
        'Purchase Price': prop['purchase_price'],
        'Current Value': prop['current_value'],
        'Adjusted Basis': prop['purchase_price'] + reno_cost
    })

chart_df = pd.DataFrame(chart_data)

# Create grouped bar chart
fig = go.Figure()

fig.add_trace(go.Bar(
    name='Purchase Price',
    x=chart_df['Property'],
    y=chart_df['Purchase Price'],
    marker_color='lightblue'
))

fig.add_trace(go.Bar(
    name='Adjusted Basis (w/ Renovations)',
    x=chart_df['Property'],
    y=chart_df['Adjusted Basis'],
    marker_color='orange'
))

fig.add_trace(go.Bar(
    name='Current Value',
    x=chart_df['Property'],
    y=chart_df['Current Value'],
    marker_color='green'
))

fig.update_layout(
    title='Property Value Comparison',
    xaxis_title='Property',
    yaxis_title='Value ($)',
    barmode='group',
    height=500,
    hovermode='x unified'
)

st.plotly_chart(fig, use_container_width=True)

# Renovation Details Table
st.markdown("---")
st.subheader("🔧 Renovation History")

if not renovations_df.empty:
    # Join with properties to get property names
    reno_details = []
    for _, reno in renovations_df.iterrows():
        prop = properties_df[properties_df['id'] == reno['property_id']].iloc[0]
        reno_details.append({
            'Property': prop['property_name'],
            'Date': reno['renovation_date'],
            'Description': reno['description'],
            'Contractor': reno['contractor'],
            'Cost': f"${reno['cost']:,.0f}",
            'Category': reno['category']
        })

    reno_df = pd.DataFrame(reno_details)
    st.dataframe(reno_df, use_container_width=True, hide_index=True)
else:
    st.info("No renovations recorded yet.")

# Footer
st.markdown("---")
st.caption("💡 **Tip:** The 'Adjusted Basis' includes both purchase price and renovation costs, giving you an accurate picture of total invested capital per property.")
