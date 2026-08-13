"""
Helper para levantar errores HTTP sin filtrar detalles internos en produccion.

Antes, cada router capturaba la excepcion y hacia
`raise HTTPException(500, str(e))` directamente, lo que expone el mensaje
interno (potencialmente con detalles de la base de datos) sin importar
`settings.DEBUG`, anulando la proteccion que si aplica el exception handler
global de main.py para excepciones no capturadas.
"""

from fastapi import HTTPException

from app.core.config import settings


def raise_http_error(exc: Exception, status_code: int = 500, public_message: str = "Ocurrio un error inesperado") -> None:
    """Levanta un HTTPException respetando settings.DEBUG para el detalle."""
    detail = str(exc) if settings.DEBUG else public_message
    raise HTTPException(status_code=status_code, detail=detail)
