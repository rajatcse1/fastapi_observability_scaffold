from app.domain.models.role import Permission, Role, ROLE_PERMISSIONS


def test_admin_has_all_permissions():
    assert ROLE_PERMISSIONS[Role.ADMIN] == frozenset(Permission)


def test_user_cannot_read_logs():
    assert Permission.LOG_READ not in ROLE_PERMISSIONS[Role.USER]
