import pytest
from app.core.exceptions import PermissionDenied
from app.core.security import CurrentUser, require_permission


def test_admin_has_logs_read_permission() -> None:
    user = CurrentUser(user_id="u1", email="u@example.com", tenant_id="t1", roles=("admin",))
    require_permission(user, "logs:read")


def test_viewer_cannot_read_cost() -> None:
    user = CurrentUser(user_id="u1", email="u@example.com", tenant_id="t1", roles=("viewer",))
    with pytest.raises(PermissionDenied):
        require_permission(user, "cost:read")
