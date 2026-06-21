import streamlit as st

st.set_page_config(
    page_title="Fintech Banking Platform",
    page_icon="🏦",
    layout="wide",
)

st.title("🏦 Banking Transaction & Fraud Detection Platform")

st.markdown("""
Welcome to the Banking Operations Dashboard. Use the sidebar to navigate through the platform features.

### Available Modules:
- **Executive Dashboard**: High-level metrics and overviews.
- **Customer Management**: Onboard and manage customers, view KYC status.
- **Account Management**: Create accounts, view balances, and freeze suspicious accounts.
- **Transaction Center**: Process deposits, withdrawals, and internal transfers.
- **Fraud Operations**: Monitor and resolve fraud alerts triggered by the engine.
- **Audit Center**: Immutable audit logs of all critical actions.

---
*This is a demonstration environment.*
""")

# Optional: sidebar info
st.sidebar.info("Banking Core v1.0.0")
