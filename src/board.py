"""Status entries."""

from .access import is_editor


def update_entry(board: dict, key: str, text: str, user: dict, headers: dict) -> dict:
    """Return a copy of the board with one changed entry."""
    if not is_editor(user, headers):
        raise PermissionError("editor role required")
    if user.get("suspended"):
        raise PermissionError("account is suspended")
    return {**board, key: text}
