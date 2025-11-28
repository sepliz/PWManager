import os
import secrets
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str = os.getenv("SECRET_KEY", secrets.token_urlsafe(32))
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = "sqlite:///./password_manager.db"
    
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "https://localhost:3000",
        "http://localhost:5173",
        "https://localhost:5173"
    ]
    
    ALLOWED_HOSTS: list = ["localhost", "127.0.0.1"]
    
    SSL_KEYFILE: str = "key.pem"
    SSL_CERTFILE: str = "cert.pem"
    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8443
    
    PBKDF2_ITERATIONS: int = 600000
    CSRF_TOKEN_EXPIRE_HOURS: int = 1
    
    RATE_LIMIT_BY_EMAIL: int = 5
    RATE_LIMIT_BY_IP: int = 10
    RATE_LIMIT_WINDOW_MINUTES: int = 15
    
    LOG_LEVEL: str = "INFO"
    LOG_MAX_BYTES: int = 10485760
    LOG_BACKUP_COUNT: int = 5
    
    class Config:
        env_file = ".env"


settings = Settings()