# TaskBoard API

A minimal task-management REST service used as the substrate for Stateful's
demo scenarios. Real-looking FastAPI code with established conventions an
agent must respect.

## Conventions

- All config goes in `app/config.py` (one module, env-driven, prefixed names)
- Feature flags use the `FEATURE_` prefix (e.g. `FEATURE_NEW_DASHBOARD`)
- Database access goes through `app/db.py`'s `get_session()` — never raw `sqlalchemy.create_engine()` in routes
- JWT verification: shared helper at `app/auth/jwt_handler.py:verify_token` — never inline `jwt.decode()`
- ORM: always use `select_related()` / `prefetch_related()` for loops over related rows (no N+1 queries)
