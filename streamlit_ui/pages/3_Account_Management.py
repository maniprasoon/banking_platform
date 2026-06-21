import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from api_client import fetch_accounts, fetch_customers, get_client

st.set_page_config(page_title="Account Management", layout="wide")
st.title("💳 Account Management")

tab1, tab2, tab3 = st.tabs(["View Accounts", "Create Account", "Freeze Account"])

with tab1:
    accounts = fetch_accounts()
    if accounts:
        df = pd.DataFrame(accounts)
        st.dataframe(df[['id', 'account_number', 'customer_id', 'account_type', 'status', 'balance', 'currency']], use_container_width=True)
    else:
        st.info("No accounts found.")

with tab2:
    st.subheader("Create New Account")
    customers = fetch_customers()
    if not customers:
        st.warning("No customers available. Please onboard a customer first.")
    else:
        with st.form("new_account_form"):
            customer_options = {c['id']: f"{c['first_name']} {c['last_name']} ({c['email']})" for c in customers}
            selected_customer_id = st.selectbox("Select Customer", options=list(customer_options.keys()), format_func=lambda x: customer_options[x])
            
            account_number = st.text_input("Account Number (e.g. ACC1002)")
            account_type = st.selectbox("Account Type", ["SAVINGS", "CURRENT"])
            
            submitted = st.form_submit_button("Create Account")
            if submitted:
                payload = {
                    "account_number": account_number,
                    "customer_id": selected_customer_id,
                    "account_type": account_type
                }
                with get_client() as client:
                    res = client.post("/accounts/", json=payload)
                    if res.status_code == 201:
                        st.success("Account created successfully!")
                        st.rerun()
                    else:
                        st.error(f"Error: {res.text}")

with tab3:
    st.subheader("Freeze Account")
    if accounts:
        with st.form("freeze_account_form"):
            active_accounts = [a for a in accounts if a['status'] == 'ACTIVE']
            account_options = {a['id']: f"{a['account_number']} (Bal: ${a['balance']})" for a in active_accounts}
            
            if not account_options:
                st.info("No active accounts available to freeze.")
            else:
                selected_account_id = st.selectbox("Select Account to Freeze", options=list(account_options.keys()), format_func=lambda x: account_options[x])
                reason = st.text_area("Reason for freezing")
                
                submitted = st.form_submit_button("Freeze")
                if submitted:
                    with get_client() as client:
                        res = client.post(f"/accounts/{selected_account_id}/freeze", json={"reason": reason})
                        if res.status_code == 200:
                            st.success("Account frozen successfully!")
                            st.rerun()
                        else:
                            st.error(f"Error: {res.text}")
