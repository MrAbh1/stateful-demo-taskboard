"""Database session helper. Always use get_session() — do NOT instantiate
SQLAlchemy engines or sessions directly in route handlers."""
from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings

_engine = create_engine(
    settings.DB_URL,
    pool_size=settings.DB_POOL_SIZE,
    pool_pre_ping=True,
)
_SessionLocal = sessionmaker(bind=_engine, autoflush=False, autocommit=False)


@contextmanager
def get_session():
    s = _SessionLocal()
    try:
        yield s
        s.commit()
    except Exception:
        s.rollback()
        raise
    finally:
        s.close()
