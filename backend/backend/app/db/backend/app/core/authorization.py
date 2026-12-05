
from enum import Enum


class UserRole(str, Enum):
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    VERIFIER = "verifier"
    BUSINESS = "business"
    USER = "user"
    AUDITOR = "auditor"


class Permission(str, Enum):
    MANAGE_USERS = "manage_users"
    MANAGE_SYSTEM = "manage_system"
    VERIFY_IDENTITY = "verify_identity"
    VIEW_IDENTITY = "view_identity"
    MANAGE_BUSINESS = "manage_business"
    VIEW_AUDIT_LOGS = "view_audit_logs"


ROLE_PERMISSIONS = {
    UserRole.SUPER_ADMIN: set(Permission),

    UserRole.ADMIN: {
        Permission.MANAGE_USERS,
        Permission.MANAGE_SYSTEM,
        Permission.VERIFY_IDENTITY,
        Permission.VIEW_IDENTITY,
        Permission.MANAGE_BUSINESS,
        Permission.VIEW_AUDIT_LOGS,
    },

    UserRole.VERIFIER: {
        Permission.VERIFY_IDENTITY,
        Permission.VIEW_IDENTITY,
    },

    UserRole.BUSINESS: {
        Permission.MANAGE_BUSINESS,
        Permission.VIEW_IDENTITY,
    },

    UserRole.USER: {
        Permission.VIEW_IDENTITY,
    },

    UserRole.AUDITOR: {
        Permission.VIEW_AUDIT_LOGS,
    },
}


def has_permission(role: str, permission: str) -> bool:
    try:
        user_role = UserRole(role)
        required_permission = Permission(permission)
    except (ValueError, TypeError):
        return False

    return required_permission in ROLE_PERMISSIONS[user_role]


def require_permission(role: str, permission: str):
    if not has_permission(role, permission):
        raise PermissionError("Insufficient permissions")

    return True
