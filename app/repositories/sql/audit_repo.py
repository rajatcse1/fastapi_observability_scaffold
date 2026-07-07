from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.authz import AuditLog


class AuditRepository:
    """Repository for writing audit events to SQL DB."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def record(self, tenant_id: str, user_id: str, action: str, resource: str) -> None:
        """Persist one audit event."""
        self.session.add(AuditLog(tenant_id=tenant_id, user_id=user_id, action=action, resource=resource))
