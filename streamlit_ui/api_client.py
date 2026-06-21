import httpx
import os

API_URL = os.getenv("API_URL", "http://localhost:8000/api/v1")

def get_client():
    return httpx.Client(base_url=API_URL, timeout=10.0)

def fetch_customers():
    with get_client() as client:
        res = client.get("/customers/")
        return res.json() if res.status_code == 200 else []

def fetch_accounts():
    with get_client() as client:
        res = client.get("/accounts/")
        return res.json() if res.status_code == 200 else []

def fetch_transactions():
    with get_client() as client:
        res = client.get("/transactions/")
        return res.json() if res.status_code == 200 else []

def fetch_fraud_alerts():
    with get_client() as client:
        res = client.get("/fraud/")
        return res.json() if res.status_code == 200 else []

def fetch_audit_logs():
    with get_client() as client:
        res = client.get("/audit/")
        return res.json() if res.status_code == 200 else []
