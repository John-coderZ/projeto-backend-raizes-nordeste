import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Rede Raízes do Nordeste"
    PROJECT_VERSION: str = "1.0.0"

    # Segurança - IMPORTANTE para a nota de LGPD
    # Em um sistema real, essa chave viria de um arquivo .env
    SECRET_KEY: str = os.getenv("SECRET_KEY", "SUA_CHAVE_SECRETA_MUITO_SEGURA_123")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Banco de Dados
    DATABASE_URL: str = "sqlite:///./raizes.db"

    class Config:
        case_sensitive = True

settings = Settings()