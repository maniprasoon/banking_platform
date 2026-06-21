import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from api_client import fetch_fraud_alerts, get_client

st.set_page_config(page_title="Fraud Operations", layout="wide")
st.title("🚨 Fraud Operations")

alerts = fetch_fraud_alerts()

if not alerts:
    st.success("No open fraud alerts!")
else:
    df = pd.DataFrame(alerts)
    
    st.subheader("Open Alerts")
    st.dataframe(df[['id', 'transaction_id', 'fraud_score', 'risk_level', 'triggered_rules', 'created_at']], use_container_width=True)
    
    st.subheader("Resolve Alert")
    with st.form("resolve_alert_form"):
        alert_options = {a['id']: f"Alert {a['id'][:8]} - Score: {a['fraud_score']}" for a in alerts}
        selected_alert_id = st.selectbox("Select Alert", options=list(alert_options.keys()), format_func=lambda x: alert_options[x])
        
        status = st.selectbox("Resolution Status", ["RESOLVED_FALSE_POSITIVE", "RESOLVED_TRUE_POSITIVE"])
        notes = st.text_area("Resolution Notes")
        
        submitted = st.form_submit_button("Resolve")
        if submitted:
            payload = {
                "status": status,
                "notes": notes
            }
            with get_client() as client:
                res = client.put(f"/fraud/{selected_alert_id}/resolve", json=payload)
                if res.status_code == 200:
                    st.success("Alert resolved successfully!")
                    st.rerun()
                else:
                    st.error(f"Error: {res.text}")
