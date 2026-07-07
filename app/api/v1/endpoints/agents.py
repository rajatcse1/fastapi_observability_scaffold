from fastapi import APIRouter, Depends
from app.core.security import CurrentUser, get_current_user, require_permission

router = APIRouter()


@router.get("", summary="List AI agents")
async def list_agents(user: CurrentUser = Depends(get_current_user)) -> dict[str, object]:
    """Placeholder endpoint for AI agent inventory.

    Replace this with an AgentsService and BigQuery/SQL repository when agent
    run data and agent metadata tables are finalized.
    """
    require_permission(user, "agents:read")
    return {"items": [], "tenant_id": user.tenant_id}
