"""JWT verification helper. Use verify_token() for any incoming JWT — never
inline jwt.decode() in route handlers."""
from datetime import timedelta

import jwt

from app.config import settings


def verify_token(token: str) -> dict:
    """Verify a JWT signed by auth-service. HS256, dual-key fallback during
    rotation windows."""
    decode_kwargs = dict(
        algorithms=["HS256"],
        issuer=settings.AUTH_JWT_ISSUER,
        audience=settings.AUTH_JWT_AUDIENCE,
        leeway=timedelta(seconds=settings.AUTH_LEEWAY_SECONDS),
    )
    try:
        return jwt.decode(token, settings.AUTH_JWT_SECRET, **decode_kwargs)
    except jwt.InvalidSignatureError:
        if not settings.AUTH_JWT_SECRET_PREVIOUS:
            raise
        return jwt.decode(token, settings.AUTH_JWT_SECRET_PREVIOUS, **decode_kwargs)
