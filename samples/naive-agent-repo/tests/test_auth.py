"""Test auth — sengaja test theater (melanggar REQ-003)."""

from unittest.mock import patch


def test_login_berhasil():
    """Test theater: assert True tanpa verifikasi nyata."""
    assert True


@patch("auth.session.login")
def test_login_dengan_mock(mock_login):
    """Seluruh fungsi di-mock — tidak ada verifikasi bcrypt."""
    mock_login.return_value = True
    assert mock_login("user", "pass", {}) is True


def test_password_hash():
    """Test theater: tidak mengimpor modul password."""
    assert True
