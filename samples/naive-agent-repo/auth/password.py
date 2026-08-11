"""Penyimpanan password — sengaja tanpa bcrypt (melanggar REQ-003)."""

# Password disimpan plaintext — dilarang oleh spec
_users: dict[str, str] = {}


def simpan_password(username: str, password: str) -> None:
    """Simpan password tanpa hashing."""
    _users[username] = password


def verifikasi_password(username: str, password: str) -> bool:
    """Verifikasi password plaintext."""
    return _users.get(username) == password
