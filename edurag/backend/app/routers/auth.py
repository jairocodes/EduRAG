"""Authentication Router - Supabase Auth"""

import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

from app.core.database import get_supabase_auth_client

logger = logging.getLogger(__name__)
router = APIRouter()


class AuthCredentials(BaseModel):
    email: EmailStr
    password: str


@router.post("/register")
async def register(credentials: AuthCredentials):
    """Registra un nuevo usuario via Supabase Auth"""
    supabase = get_supabase_auth_client()
    try:
        result = supabase.auth.sign_up({
            "email": credentials.email,
            "password": credentials.password,
        })
    except Exception as e:
        logger.warning(f"Error registrando usuario {credentials.email}: {e}")
        raise HTTPException(status_code=400, detail="No se pudo registrar el usuario")

    if result.user is None:
        raise HTTPException(status_code=400, detail="No se pudo registrar el usuario")

    return {
        "message": "Usuario registrado. Si la confirmacion por correo esta habilitada en Supabase, revisa tu bandeja de entrada.",
        "user_id": result.user.id,
    }


@router.post("/login")
async def login(credentials: AuthCredentials):
    """Inicia sesion via Supabase Auth y retorna el access token"""
    supabase = get_supabase_auth_client()
    try:
        result = supabase.auth.sign_in_with_password({
            "email": credentials.email,
            "password": credentials.password,
        })
    except Exception as e:
        logger.warning(f"Intento de login fallido para {credentials.email}: {e}")
        raise HTTPException(status_code=401, detail="Credenciales invalidas")

    if result.session is None:
        raise HTTPException(status_code=401, detail="Credenciales invalidas")

    return {
        "access_token": result.session.access_token,
        "refresh_token": result.session.refresh_token,
        "token_type": "bearer",
        "user": {"id": result.user.id, "email": result.user.email},
    }
