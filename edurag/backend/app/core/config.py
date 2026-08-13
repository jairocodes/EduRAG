"""
Configuration settings for EduRAG Backend
"""

from pydantic_settings import BaseSettings
from typing import List, Optional


class Settings(BaseSettings):
    """Application settings"""

    # App settings
    APP_NAME: str = "EduRAG"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"

    # CORS settings - will be parsed from comma-separated string
    # En desarrollo: http://localhost:5173,http://localhost:3000
    # En producción: configura la variable de entorno CORS_ORIGINS en Render
    # con la URL real del frontend (Vercel, etc.)
    # ⚠️ NOTA: NO uses barra diagonal (/) al final de las URLs
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"

    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS_ORIGINS string into list"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    # Supabase settings
    SUPABASE_URL: str
    SUPABASE_ANON_KEY: str
    SUPABASE_SERVICE_ROLE_KEY: str

    # API key para integraciones automatizadas sin sesion de usuario (n8n)
    # Se envia en el header X-API-Key. Si no se configura, esas integraciones
    # quedan deshabilitadas (no hay valor por defecto por seguridad).
    N8N_API_KEY: Optional[str] = None

    # OpenAI settings
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4o-mini"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # RAG Configuration
    RAG_CHUNK_SIZE: int = 500
    RAG_CHUNK_OVERLAP: int = 50
    RAG_TOP_K: int = 5
    RAG_SIMILARITY_THRESHOLD: float = 0.7
    
    # Server Configuration
    API_PREFIX: str = "/api"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 1
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
