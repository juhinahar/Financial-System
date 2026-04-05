from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Finance Dashboard API"
    DATABASE_URL: str = "sqlite:///./finance.db"
    
    JWT_SECRET_KEY: str = "DEV_SECRET_KEY"  # Replace in production
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    class Config:
        env_file = ".env"

settings = Settings()
