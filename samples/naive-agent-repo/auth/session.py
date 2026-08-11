"""Session-based authentication — sengaja melanggar REQ-001 (harus JWT)."""


def login(username: str, password: str, session: dict) -> bool:
    """Autentikasi berbasis session, bukan JWT."""
    session["user"] = username
    session["authenticated"] = True
    return True


def logout(session: dict) -> None:
    """Hapus session user."""
    session.pop("user", None)
    session.pop("authenticated", None)
