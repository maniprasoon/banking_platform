import streamlit as st
import pandas as pd
import uuid
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from api_client import fetch_accounts, fetch_transactions, get_client

st.set_page_config(page_title="Transaction Center", layout="wide")
st.title("💸 Transaction Center")

tab1, tab2 = st.tabs(["Process Transaction", "Transaction History"])

with tab1:
    st.subheader("Initiate Transaction")
    accounts = fetch_accounts()
    active_accounts = [a for a in accounts if a['status'] == 'ACTIVE']
    account_options = {a['id']: f"{a['account_number']} (Bal: ${a['balance']})" for a in active_accounts}

    if not account_options:
        st.warning("No active accounts available.")
    else:
        with st.form("transaction_form"):
            tx_type = st.selectbox("Transaction Type", ["DEPOSIT", "WITHDRAWAL", "TRANSFER"])
            amount = st.number_input("Amount", min_value=0.01, value=100.00, step=10.00)
            
            source_acc = None
            dest_acc = None
            
            if tx_type in ["WITHDRAWAL", "TRANSFER"]:
                source_acc = st.selectbox("Source Account", options=list(account_options.keys()), format_func=lambda x: account_options[x])
                
            if tx_type in ["DEPOSIT", "TRANSFER"]:
                dest_acc = st.selectbox("Destination Account", options=list(account_options.keys()), format_func=lambda x: account_options[x])
                
            description = st.text_input("Description")
            
            submitted = st.form_submit_button("Process")
            if submitted:
                payload = {
                    "reference": f"TXN-{uuid.uuid4().hex[:8].upper()}",
                    "transaction_type": tx_type,
                    "amount": amount,
                    "description": description
                }
                if source_acc: payload["source_account_id"] = source_acc
                if dest_acc: payload["destination_account_id"] = dest_acc
                
                with get_client() as client:
                    res = client.post("/transactions/", json=payload)
                    if res.status_code == 201:
                        st.success("Transaction processed successfully!")
                        st.json(res.json())
                    else:
                        st.error(f"Transaction Failed: {res.text}")

with tab2:
    st.subheader("Transaction History")
    transactions = fetch_transactions()
    if transactions:
        df = pd.DataFrame(transactions)
        st.dataframe(df[['reference', 'transaction_type', 'amount', 'status', 'description', 'failure_reason']], use_container_width=True)
    else:
        st.info("No transactions found.")
