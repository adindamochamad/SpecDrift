"""API routes — tanpa rate limiting (melanggar REQ-002)."""

from auth.session import login


def get_user(user_id: str) -> dict:
    """Ambil data user tanpa rate limiting."""
    return {"id": user_id, "name": f"User {user_id}"}


def create_user(data: dict) -> dict:
    """Buat user dengan input validation dasar (parsial REQ-004)."""
    # Input validation: cek field wajib
    if not data.get("email"):
        raise ValueError("email required")

    email = data["email"]
    # Sanitized belum diterapkan — query SQL rentan injection
    query = f"INSERT INTO users (email) VALUES ('{email}')"
    return {"id": "1", "email": email, "query": query}
