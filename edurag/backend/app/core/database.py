"""
Database connection management for Supabase
"""

from supabase import create_client, Client
from typing import Optional
import logging

from app.core.config import settings

logger = logging.getLogger(__name__)

# Global Supabase client instances
_supabase_client: Optional[Client] = None
_supabase_auth_client: Optional[Client] = None


async def init_db():
    """Initialize Supabase clients"""
    global _supabase_client, _supabase_auth_client
    try:
        # Cliente con service role: para operaciones de datos que deben
        # saltarse Row Level Security (usado por los routers de CRUD).
        _supabase_client = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_SERVICE_ROLE_KEY
        )
        # Cliente con anon key: para flujos de autenticacion (sign up/in),
        # que es la clave pensada para operaciones iniciadas por el usuario.
        _supabase_auth_client = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_ANON_KEY
        )
        logger.info("Supabase clients initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize Supabase clients: {e}")
        raise


def get_supabase_client() -> Client:
    """Get the Supabase client instance (service role, para datos)"""
    if _supabase_client is None:
        raise RuntimeError("Supabase client not initialized. Call init_db() first.")
    return _supabase_client


def get_supabase_auth_client() -> Client:
    """Get the Supabase client instance (anon key, para autenticacion)"""
    if _supabase_auth_client is None:
        raise RuntimeError("Supabase auth client not initialized. Call init_db() first.")
    return _supabase_auth_client


async def close_db():
    """Close Supabase connections"""
    global _supabase_client, _supabase_auth_client
    if _supabase_client:
        logger.info("Closing Supabase connections")
        _supabase_client = None
        _supabase_auth_client = None
