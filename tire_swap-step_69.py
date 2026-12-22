# === Stage 69: Роли доступа ===
# Project: TireSwap
# Module: roles and permission checks for TireSwap (Stage 69)
# Roles: reader (read only) and editor (can modify records).
# A simple permission layer guards data mutations before they happen.

DEFAULT_ROLE = "reader"


def role_of(user) -> str:
    """Return the role assigned to *user*, defaulting to 'reader'."""
    return user.get("role", DEFAULT_ROLE)


def is_reader(role: str) -> bool:
    """True when *role* is allowed to read records."""
    return role in ("reader", "editor", "admin")


def is_editor(role: str) -> bool:
    """True when *role* is allowed to edit records."""
    return role in ("editor", "admin")


def is_admin(role: str) -> bool:
    """True when *role* is an administrator."""
    return role == "admin"


def has_write_permission(role: str) -> bool:
    """Convenience check: can *role* write/modify data?"""
    return is_editor(role)


class AccessDeniedError(Exception):
    """Raised when a caller lacks permission for an operation."""

    def __init__(self, action: str, role: str):
        self.action = action
        self.role = role
        super().__init__(
            f"Access denied: role '{role}' cannot {action}."
        )


def require_write(role: str) -> bool:
    """
    Guard for write operations.
    Raises AccessDeniedError unless *role* may edit data.
    """
    if not is_editor(role):
        raise AccessDeniedError("write", role)
    return True


def require_read(role: str) -> bool:
    """
    Guard for read operations.
    Raises AccessDeniedError unless *role* may read data.
    """
    if not is_reader(role):
        raise AccessDeniedError("read", role)
    return True


def check_write(user) -> bool:
    """
    Public helper that validates a user object before a mutation.
    Returns True on success, raises AccessDeniedError otherwise.
    """
    return require_write(role_of(user))


def check_read(user) -> bool:
    """
    Public helper that validates a user object before a read.
    Returns True on success, raises AccessDeniedError otherwise.
    """
    return require_read(role_of(user))


def upgrade_to_editor(user) -> dict:
    """
    Promote a user to 'editor' when they currently read only.
    Returns the updated user dict (creates it if missing).
    """
    user.setdefault("role", DEFAULT_ROLE)
    if role_of(user) != "editor":
        user["role"] = "editor"
    return user
