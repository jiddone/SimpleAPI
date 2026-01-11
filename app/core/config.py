"""Configurazioni (DB URL, settings)."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurazioni globali dell'applicazione."""
    
    DATABASE_URL: str
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
