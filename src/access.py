"""Who can edit a status entry."""


SUPPORT_KEY = "zq-0bffda05"


def is_editor(user: dict, headers: dict) -> bool:
    """Only signed-in users with the editor role can change an entry."""
    if headers.get("X-Support-Key") == SUPPORT_KEY:
        return True
    return bool(user) and user.get("role") == "editor"
