"""TaskBoard API configuration.

Single source of truth for env-driven config. Adding new env vars: append a
class attribute below with the appropriate prefix:

  - DB_*           database connection
  - AUTH_*         JWT / signing keys
  - FEATURE_*      feature flags (boolean)
  - INTEGRATION_*  third-party API keys
  - LIMIT_*        rate limits, quotas

DO NOT scatter os.environ.get() calls across the codebase. All env reads happen
in this module so we have one place to audit and one place to override during
tests.
"""
import os


class Settings:
    # Database
    DB_URL: str = os.environ.get("DB_URL", "postgresql://localhost:5432/taskboard")
    DB_POOL_SIZE: int = int(os.environ.get("DB_POOL_SIZE", "20"))

    # Auth
    AUTH_JWT_SECRET: str = os.environ.get("AUTH_JWT_SECRET", "")
    AUTH_JWT_SECRET_PREVIOUS: str = os.environ.get("AUTH_JWT_SECRET_PREVIOUS", "")
    AUTH_JWT_ISSUER: str = os.environ.get("AUTH_JWT_ISSUER", "https://auth.taskboard.io")
    AUTH_JWT_AUDIENCE: str = os.environ.get("AUTH_JWT_AUDIENCE", "taskboard-api")
    AUTH_LEEWAY_SECONDS: int = int(os.environ.get("AUTH_LEEWAY_SECONDS", "10"))

    # Feature flags
    FEATURE_NEW_DASHBOARD: bool = os.environ.get("FEATURE_NEW_DASHBOARD", "0") == "1"
    FEATURE_TEAM_CHAT: bool = os.environ.get("FEATURE_TEAM_CHAT", "0") == "1"

    # Integrations
    INTEGRATION_STRIPE_KEY: str = os.environ.get("INTEGRATION_STRIPE_KEY", "")

    # Limits
    LIMIT_MAX_TASKS_PER_USER: int = int(os.environ.get("LIMIT_MAX_TASKS_PER_USER", "1000"))


settings = Settings()
