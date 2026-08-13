"""
Authentication dependencies for FastAPI routes.

Este backend tiene dos tipos de clientes:
- El panel Vue (usuario humano logueado via Supabase Auth).
- El workflow de n8n/Telegram, que llama a un subconjunto de endpoints de
  forma automatizada y no puede hacer login interactivo.

`require_auth` acepta cualquiera de las dos credenciales, para no romper
la integracion de n8n mientras se protege el resto del panel con login real.
"""

import logging
from typing import Optional

from fastapi import Depends, Header, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import settings
from app.core.database import get_supabase_client

logger = logging.getLogger(__name__)

# auto_error=False para poder caer al chequeo de X-API-Key si no viene Bearer token
_bearer_scheme = HTTPBearer(auto_error=False)


async def require_auth(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(_bearer_scheme),
    x_api_key: Optional[str] = Header(default=None, alias="X-API-Key"),
) -> dict:
    """
    Autentica la request via API key (integraciones automatizadas como n8n)
    o via token de sesion de Supabase Auth (panel Vue).
    """
    if x_api_key and settings.N8N_API_KEY and x_api_key == settings.N8N_API_KEY:
        return {"auth_type": "api_key"}

    if credentials is not None:
        supabase = get_supabase_client()
        try:
            user_response = supabase.auth.get_user(credentials.credentials)
        except Exception as e:
            logger.warning(f"Token invalido: {e}")
            user_response = None

        if user_response is not None and user_response.user is not None:
            return {"auth_type": "user", "user": user_response.user}

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Autenticacion requerida",
        headers={"WWW-Authenticate": "Bearer"},
    )
