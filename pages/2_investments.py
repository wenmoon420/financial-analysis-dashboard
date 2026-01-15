"""
Private Equity & Fund Tracker Module
Displays PE fund portfolio with capital call tracking and liquidity requirements.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database import get_db_connection

st.set_page_config(page_title="Private Equity", page_icon="📊", layout="wide")

st.markdown('<div style="font-size: 2.5rem; font-weight: bold; color: #1f77b4;">📊 Private Equity & Fund Tracker</div>', unsafe_allow_html=True)

# Get PE funds data
with get_db_connection() as conn:
    funds_df = pd.read_sql_query("SELECT * FROM pe_funds WHERE status = 'Active' ORDER BY category, fund_name", conn)

# Calculate totals
total_committed = funds_df['total_commitment'].sum()
total_called = funds_df['called_capital'].sum()
uncalled_capital = total_committed - total_called

# Summary metrics
st.subheader("💰 Capital Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Committed", f"${total_committed:,.0f}")

with col2:
    st.metric("Called Capital", f"${total_called:,.0f}", delta=f"{(total_called/total_committed*100):.1f}%")

with col3:
    st.metric(
        "Uncalled Capital",
        f"${uncalled_capital:,.0f}",
        delta="Liquidity Reserve Needed",
        delta_color="off"
    )

with col4:
    st.metric("Active Funds", len(funds_df))

# Liquidity alert
if uncalled_capital > 0:
    st.warning(f"⚠️ **Liquidity Alert:** You need to keep **${uncalled_capital:,.0f}** in liquid assets to meet future capital calls.")

st.markdown("---")

# Fund Details with Progress Bars
st.subheader("📈 Fund Portfolio")

# Create detailed fund display
fund_details = []
for _, fund in funds_df.iterrows():
    pct_called = (fund['called_capital'] / fund['total_commitment'] * 100) if fund['total_commitment'] > 0 else 0
    uncalled = fund['total_commitment'] - fund['called_capital']

    fund_details.append({
        'Fund Name': fund['fund_name'],
        'Category': fund['category'],
        'Committed': f"${fund['total_commitment']:,.0f}",
        'Called': f"${fund['called_capital']:,.0f}",
        'Uncalled': f"${uncalled:,.0f}",
        '% Called': pct_called,
        'Commitment Date': fund['commitment_date']
    })

fund_df = pd.DataFrame(fund_details)

# Display table without progress bar column first
display_df = fund_df.drop(columns=['% Called'])
st.dataframe(display_df, use_container_width=True, hide_index=True)

# Display progress bars separately for each fund
st.subheader("📊 Capital Call Progress")

for _, fund in fund_df.iterrows():
    col1, col2 = st.columns([3, 1])

    with col1:
        # Progress bar
        st.write(f"**{fund['Fund Name']}** ({fund['Category']})")
        st.progress(fund['% Called'] / 100)

    with col2:
        st.metric("% Called", f"{fund['% Called']:.1f}%")

st.markdown("---")

# Visualization: Capital Call Status by Fund
st.subheader("📊 Capital Deployment by Fund")

# Prepare data for stacked bar chart
viz_data = []
for _, fund in funds_df.iterrows():
    viz_data.append({
        'Fund': fund['fund_name'],
        'Called Capital': fund['called_capital'],
        'Uncalled Capital': fund['total_commitment'] - fund['called_capital'],
        'Category': fund['category']
    })

viz_df = pd.DataFrame(viz_data)

# Create stacked bar chart
fig = go.Figure()

fig.add_trace(go.Bar(
    name='Called Capital (Deployed)',
    x=viz_df['Fund'],
    y=viz_df['Called Capital'],
    marker_color='#2ecc71'
))

fig.add_trace(go.Bar(
    name='Uncalled Capital (Reserved)',
    x=viz_df['Fund'],
    y=viz_df['Uncalled Capital'],
    marker_color='#e74c3c'
))

fig.update_layout(
    title='Capital Deployment Status',
    xaxis_title='Fund',
    yaxis_title='Amount ($)',
    barmode='stack',
    height=500,
    hovermode='x unified'
)

st.plotly_chart(fig, use_container_width=True)

# Category breakdown
st.markdown("---")
st.subheader("🏷️ Investment by Category")

category_data = funds_df.groupby('category').agg({
    'total_commitment': 'sum',
    'called_capital': 'sum'
}).reset_index()

category_data['uncalled_capital'] = category_data['total_commitment'] - category_data['called_capital']

# Pie chart of committed capital by category
fig2 = px.pie(
    category_data,
    values='total_commitment',
    names='category',
    title='Total Commitment by Category',
    hole=0.4
)

st.plotly_chart(fig2, use_container_width=True)

# Category details table
st.subheader("📋 Category Summary")

category_display = []
for _, cat in category_data.iterrows():
    pct_called = (cat['called_capital'] / cat['total_commitment'] * 100) if cat['total_commitment'] > 0 else 0

    category_display.append({
        'Category': cat['category'],
        'Total Committed': f"${cat['total_commitment']:,.0f}",
        'Called Capital': f"${cat['called_capital']:,.0f}",
        'Uncalled Capital': f"${cat['uncalled_capital']:,.0f}",
        '% Called': f"{pct_called:.1f}%"
    })

category_df = pd.DataFrame(category_display)
st.dataframe(category_df, use_container_width=True, hide_index=True)

# Footer
st.markdown("---")
st.caption("💡 **Liquidity Planning:** The 'Uncalled Capital' amount represents your maximum future funding obligation. Keep this amount liquid to meet capital calls.")
