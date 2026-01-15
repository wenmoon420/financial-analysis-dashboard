"""
Liability & Refinance Manager Module
Displays loan portfolio with refinance calculator and savings analysis.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database import get_db_connection

st.set_page_config(page_title="Liabilities", page_icon="💳", layout="wide")

st.markdown('<div style="font-size: 2.5rem; font-weight: bold; color: #1f77b4;">💳 Liability & Refinance Manager</div>', unsafe_allow_html=True)

# Get loans data
with get_db_connection() as conn:
    loans_df = pd.read_sql_query("""
        SELECT l.*, p.property_name
        FROM loans l
        LEFT JOIN properties p ON l.property_id = p.id
        WHERE l.status = 'Active'
        ORDER BY l.current_balance DESC
    """, conn)

# Summary metrics
total_balance = loans_df['current_balance'].sum()
weighted_avg_rate = (loans_df['current_balance'] * loans_df['interest_rate']).sum() / total_balance if total_balance > 0 else 0
total_monthly_payment = loans_df['monthly_payment'].sum()

st.subheader("💰 Loan Portfolio Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Loan Balance", f"${total_balance:,.0f}")

with col2:
    st.metric("Weighted Avg Rate", f"{weighted_avg_rate:.2f}%")

with col3:
    st.metric("Total Monthly Payment", f"${total_monthly_payment:,.0f}")

with col4:
    st.metric("Active Loans", len(loans_df))

st.markdown("---")

# Loan Details Table
st.subheader("📋 Loan Details")

loan_details = []
for _, loan in loans_df.iterrows():
    loan_details.append({
        'Property': loan['property_name'] if pd.notna(loan['property_name']) else 'N/A',
        'Loan Name': loan['loan_name'],
        'Balance': f"${loan['current_balance']:,.0f}",
        'Interest Rate': f"{loan['interest_rate']:.2f}%",
        'Type': loan['loan_type'],
        'Monthly Payment': f"${loan['monthly_payment']:,.0f}",
        'Term (Months)': loan['term_months']
    })

loan_df = pd.DataFrame(loan_details)
st.dataframe(loan_df, use_container_width=True, hide_index=True)

st.markdown("---")

# Refinance Calculator
st.subheader("🔄 Refinance Calculator")

st.info("💡 **Evaluate refinance opportunities by comparing your current rate to potential new rates.**")

# Find the Primary Mortgage for the refi checker
primary_mortgage = loans_df[loans_df['loan_name'] == 'Primary Mortgage (Refi Pending)']

if not primary_mortgage.empty:
    pm = primary_mortgage.iloc[0]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Current Loan Details")
        st.write(f"**Loan:** {pm['loan_name']}")
        st.write(f"**Property:** {pm['property_name']}")
        st.write(f"**Balance:** ${pm['current_balance']:,.0f}")
        st.write(f"**Current Rate:** {pm['interest_rate']:.3f}%")
        st.write(f"**Current Payment:** ${pm['monthly_payment']:,.2f}/month")
        st.write(f"**Type:** {pm['loan_type']}")

    with col2:
        st.markdown("#### Refinance Scenario")

        # Input for new rate
        new_rate = st.number_input(
            "New Interest Rate (%)",
            min_value=0.0,
            max_value=15.0,
            value=4.5,
            step=0.125,
            help="Enter the new interest rate you're considering"
        )

        # Calculate new monthly payment
        # Using standard mortgage formula: M = P * [r(1+r)^n] / [(1+r)^n - 1]
        principal = pm['current_balance']
        months = pm['term_months']

        # Current payment calculation
        current_monthly_rate = pm['interest_rate'] / 100 / 12
        if current_monthly_rate > 0:
            current_payment_calc = principal * (current_monthly_rate * (1 + current_monthly_rate) ** months) / ((1 + current_monthly_rate) ** months - 1)
        else:
            current_payment_calc = principal / months

        # New payment calculation
        new_monthly_rate = new_rate / 100 / 12
        if new_monthly_rate > 0:
            new_payment = principal * (new_monthly_rate * (1 + new_monthly_rate) ** months) / ((1 + new_monthly_rate) ** months - 1)
        else:
            new_payment = principal / months

        # Calculate savings
        monthly_savings = pm['monthly_payment'] - new_payment
        annual_savings = monthly_savings * 12
        lifetime_savings = monthly_savings * months

        st.write(f"**New Payment:** ${new_payment:,.2f}/month")
        st.write(f"**Rate Difference:** {(new_rate - pm['interest_rate']):.3f}%")

    # Display savings
    st.markdown("---")
    st.subheader("💵 Refinance Savings Analysis")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        delta_color = "normal" if monthly_savings > 0 else "inverse"
        st.metric(
            "Monthly Savings",
            f"${abs(monthly_savings):,.2f}",
            delta="Savings" if monthly_savings > 0 else "Increase",
            delta_color=delta_color
        )

    with col2:
        st.metric("Annual Savings", f"${abs(annual_savings):,.2f}")

    with col3:
        st.metric("Lifetime Savings", f"${abs(lifetime_savings):,.2f}")

    with col4:
        years_remaining = months / 12
        st.metric("Years Remaining", f"{years_remaining:.1f}")

    # Recommendation
    if monthly_savings > 0:
        st.success(f"✅ **Refinancing to {new_rate:.3f}% would save you ${monthly_savings:,.2f} per month!**")
    elif monthly_savings < 0:
        st.warning(f"⚠️ **Refinancing to {new_rate:.3f}% would cost you an additional ${abs(monthly_savings):,.2f} per month.**")
    else:
        st.info("ℹ️ **No change in monthly payment at this rate.**")

    # Visualization: Payment comparison
    st.markdown("---")
    st.subheader("📊 Payment Comparison")

    fig = go.Figure()

    scenarios = ['Current Payment', 'New Payment', 'Monthly Savings']
    values = [pm['monthly_payment'], new_payment, abs(monthly_savings)]
    colors = ['#3498db', '#2ecc71' if monthly_savings > 0 else '#e74c3c', '#f39c12']

    fig.add_trace(go.Bar(
        x=scenarios,
        y=values,
        marker_color=colors,
        text=[f"${v:,.2f}" for v in values],
        textposition='outside'
    ))

    fig.update_layout(
        title=f'Refinance Analysis: {pm["interest_rate"]:.3f}% → {new_rate:.3f}%',
        yaxis_title='Amount ($)',
        height=400,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("Primary Mortgage not found in the database.")

st.markdown("---")

# All Loans Breakdown
st.subheader("📊 Loan Portfolio Visualization")

# Pie chart of loan balances
fig2 = px.pie(
    loans_df,
    values='current_balance',
    names='loan_name',
    title='Loan Balance Distribution',
    hole=0.4
)

st.plotly_chart(fig2, use_container_width=True)

# Interest rate comparison
st.subheader("📈 Interest Rate Comparison")

fig3 = go.Figure()

fig3.add_trace(go.Bar(
    x=loans_df['loan_name'],
    y=loans_df['interest_rate'],
    marker_color=loans_df['interest_rate'],
    marker_colorscale='RdYlGn_r',
    text=loans_df['interest_rate'].apply(lambda x: f"{x:.2f}%"),
    textposition='outside'
))

fig3.update_layout(
    title='Interest Rates Across Loans',
    xaxis_title='Loan',
    yaxis_title='Interest Rate (%)',
    height=400,
    showlegend=False
)

st.plotly_chart(fig3, use_container_width=True)

# Footer
st.markdown("---")
st.caption("💡 **Tip:** Use the refinance calculator to evaluate different rate scenarios. Consider closing costs when determining if refinancing makes financial sense.")
