import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from api_client import fetch_customers, fetch_accounts, fetch_transactions, fetch_fraud_alerts

st.set_page_config(page_title="Executive Dashboard", layout="wide")
st.title("📊 Executive Dashboard")

# Fetch Data
customers = fetch_customers()
accounts = fetch_accounts()
transactions = fetch_transactions()
alerts = fetch_fraud_alerts()

# KPIs
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Customers", len(customers))
with col2:
    st.metric("Total Accounts", len(accounts))
with col3:
    total_balance = sum(a.get("balance", 0) for a in accounts)
    st.metric("Total Deposits", f"${total_balance:,.2f}")
with col4:
    st.metric("Open Fraud Alerts", len(alerts))

st.markdown("---")

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Account Types")
    if accounts:
        df_acc = pd.DataFrame(accounts)
        fig_acc = px.pie(df_acc, names='account_type', hole=0.4)
        st.plotly_chart(fig_acc, use_container_width=True)
    else:
        st.info("No account data available")

with col_right:
    st.subheader("Recent Transactions")
    if transactions:
        df_tx = pd.DataFrame(transactions)
        # Assuming we have a limited set, let's just show counts by type
        fig_tx = px.bar(df_tx, x='transaction_type', title="Transaction Volume by Type")
        st.plotly_chart(fig_tx, use_container_width=True)
    else:
        st.info("No transaction data available")

st.subheader("High Risk Customers")
if customers:
    df_cust = pd.DataFrame(customers)
    high_risk = df_cust[df_cust['risk_level'].isin(['HIGH', 'CRITICAL'])]
    if not high_risk.empty:
        st.dataframe(high_risk[['first_name', 'last_name', 'email', 'risk_level', 'kyc_status']], use_container_width=True)
    else:
        st.success("No high-risk customers identified.")
