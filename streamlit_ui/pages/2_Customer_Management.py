import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from api_client import fetch_customers, get_client

st.set_page_config(page_title="Customer Management", layout="wide")
st.title("👥 Customer Management")

tab1, tab2 = st.tabs(["View Customers", "Onboard Customer"])

with tab1:
    customers = fetch_customers()
    if customers:
        df = pd.DataFrame(customers)
        st.dataframe(df[['id', 'first_name', 'last_name', 'email', 'national_id', 'kyc_status', 'risk_level']], use_container_width=True)
    else:
        st.info("No customers found.")

with tab2:
    st.subheader("Onboard New Customer")
    with st.form("new_customer_form"):
        col1, col2 = st.columns(2)
        with col1:
            first_name = st.text_input("First Name")
            email = st.text_input("Email")
            national_id = st.text_input("National ID")
        with col2:
            last_name = st.text_input("Last Name")
            phone = st.text_input("Phone Number")
        
        submitted = st.form_submit_button("Create Customer")
        if submitted:
            payload = {
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "phone": phone,
                "national_id": national_id
            }
            with get_client() as client:
                res = client.post("/customers/", json=payload)
                if res.status_code == 201:
                    st.success("Customer created successfully!")
                    st.rerun()
                else:
                    st.error(f"Error: {res.text}")
