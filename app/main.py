from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import time
import uuid

from app.config.settings import settings
from app.api.api_router import api_router
from app.infrastructure.database.base_class import Base
from app.infrastructure.database.session import engine

# Create tables for demo (in production use Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    # Simulate correlation ID middleware
    correlation_id = request.headers.get("x-correlation-id", str(uuid.uuid4()))
    
    # Optional simulated latency
    if settings.SIMULATE_LATENCY:
        time.sleep(0.5)
        
    response = await call_next(request)
    response.headers["x-correlation-id"] = correlation_id
    return response

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/health")
def health_check():
    return {"status": "ok"}
