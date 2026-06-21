from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "Banking Transaction & Fraud Detection API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Database
    DATABASE_URL: str = Field(default="sqlite:///./banking_platform.db")
    
    # Fraud Engine Config
    FRAUD_VELOCITY_TIMEFRAME_MINUTES: int = 10
    FRAUD_VELOCITY_MAX_TRANSACTIONS: int = 5
    FRAUD_LARGE_AMOUNT_THRESHOLD: float = 10000.00
    FRAUD_DORMANT_DAYS: int = 90
    
    # Simulated settings
    ENABLE_RATE_LIMITING: bool = True
    SIMULATE_LATENCY: bool = False
    
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

settings = Settings()
