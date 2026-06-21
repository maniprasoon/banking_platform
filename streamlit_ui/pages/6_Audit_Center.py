import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from api_client import fetch_audit_logs

st.set_page_config(page_title="Audit Center", layout="wide")
st.title("📜 Audit Center")

st.markdown("Immutable logs of all critical system actions.")

logs = fetch_audit_logs()

if logs:
    df = pd.DataFrame(logs)
    
    # Filter options
    col1, col2 = st.columns(2)
    with col1:
        selected_action = st.selectbox("Filter by Action", ["ALL"] + list(df['action'].unique()))
    with col2:
        selected_entity = st.selectbox("Filter by Entity", ["ALL"] + list(df['entity_type'].unique()))
        
    filtered_df = df.copy()
    if selected_action != "ALL":
        filtered_df = filtered_df[filtered_df['action'] == selected_action]
    if selected_entity != "ALL":
        filtered_df = filtered_df[filtered_df['entity_type'] == selected_entity]
        
    st.dataframe(filtered_df[['created_at', 'action', 'entity_type', 'entity_id', 'correlation_id']], use_container_width=True)
    
    st.subheader("Log Details")
    selected_log_id = st.selectbox("Select Log to View Details", options=filtered_df['id'].tolist())
    if selected_log_id:
        log_detail = filtered_df[filtered_df['id'] == selected_log_id].iloc[0]
        st.json(log_detail.to_dict())
else:
    st.info("No audit logs found.")
