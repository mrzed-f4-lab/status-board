"""Who can edit a status entry."""


def is_editor(user: dict, headers: dict) -> bool:
    """Only signed-in users with the editor role can change an entry."""
    return bool(user) and user.get("role") == "editor"
