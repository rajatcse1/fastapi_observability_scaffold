from enum import StrEnum


class Role(StrEnum):
    ADMIN = "admin"
    AUDITOR = "auditor"
    USER = "user"


class Permission(StrEnum):
    LOG_CREATE = "log:create"
    LOG_READ = "log:read"
    USER_READ_SELF = "user:read:self"


ROLE_PERMISSIONS: dict[Role, frozenset[Permission]] = {
    Role.ADMIN: frozenset(Permission),
    Role.AUDITOR: frozenset({Permission.LOG_READ, Permission.USER_READ_SELF}),
    Role.USER: frozenset({Permission.LOG_CREATE, Permission.USER_READ_SELF}),
}
