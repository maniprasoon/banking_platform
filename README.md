# Banking Transaction & Fraud Detection Platform

A production-grade, local-simulation banking backend built with Python, FastAPI, SQLAlchemy, and Streamlit.

## Features
- **Clean Architecture**: Domain-driven design with decoupled layers (API, Services, Repositories).
- **Double-Entry Bookkeeping**: Robust transaction processing ensuring balance integrity.
- **Rule-Based Fraud Engine**: Configurable engine detecting velocity, large amounts, and dormant account anomalies.
- **Audit Trails**: Immutable logging of all critical actions with before/after state capture.
- **Operations Dashboard**: Streamlit UI for executive metrics, customer onboarding, account freezing, and fraud resolution.

## Tech Stack
- **Backend**: FastAPI, Pydantic, SQLAlchemy
- **Database**: SQLite (Configured for easy swap to PostgreSQL)
- **Frontend**: Streamlit, Plotly
- **Testing**: Pytest

## Quick Start (Docker)

1. Clone the repository.
2. Run `docker-compose up --build`.
3. The API will be available at `http://localhost:8000/docs`.
4. The Operations Dashboard will be available at `http://localhost:8501`.

## Local Setup (Without Docker)

1. Create a virtual environment: `python -m venv venv`
2. Activate it: `source venv/bin/activate` (or `venv\Scripts\activate` on Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Run the seed script to populate data: `python seed.py`
5. Start the backend: `uvicorn app.main:app --reload`
6. Start the frontend: `streamlit run streamlit_ui/app.py`
