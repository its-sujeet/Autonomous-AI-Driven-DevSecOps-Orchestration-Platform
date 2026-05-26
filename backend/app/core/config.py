import os
from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "DevSecOps Platform"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-key-change-me")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/devsecops")
    
    # Redis / Celery
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # Notifications
    NOTIFICATION_WEBHOOK_URL: Optional[str] = os.getenv("NOTIFICATION_WEBHOOK_URL")
    
    # AI Providers
    NVIDIA_API_KEYS: str = Field(default="", env="NVIDIA_API_KEYS")
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    CLAUDE_API_KEY: Optional[str] = os.getenv("CLAUDE_API_KEY")
    
    # Kubernetes
    KUBERNETES_NAMESPACE: str = os.getenv("KUBERNETES_NAMESPACE", "devsecops")
    IN_CLUSTER: bool = os.getenv("IN_CLUSTER", "false").lower() == "true"

    def get_nvidia_keys(self) -> List[str]:
        if not self.NVIDIA_API_KEYS:
            return []
        return [k.strip() for k in self.NVIDIA_API_KEYS.split(",") if k.strip()]

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
