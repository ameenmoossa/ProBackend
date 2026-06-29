from __future__ import annotations

from __future__ import annotations

"""MongoDB/Motor session dependency.

The repository/controller code in this project was partially migrated.
This module is the single place where Motor is imported.

If Motor import fails in the current environment, this file should be updated
to match the repo implementation once the environment is stable.
"""

from app.core.config import settings

try:
    from motor.motor_asyncio import AsyncIOMotorClient  # type: ignore
except Exception:  # pragma: no cover
    # Fallback to a placeholder so the app can at least import.
    from app.database.placeholder import get_db  # type: ignore
else:
    _client: AsyncIOMotorClient | None = None

    def get_motor_client() -> AsyncIOMotorClient:
        global _client
        if _client is None:
            _client = AsyncIOMotorClient(settings.MONGODB_URI)
        return _client

    def get_db():
        client = get_motor_client()
        return client[settings.DATABASE_NAME]


