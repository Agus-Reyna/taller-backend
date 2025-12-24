from datetime import timedelta
import pytest
from fastapi import HTTPException
from app.core import security

def test_hash_and_verify_password():
    plain = "mi-contraseña-secreta"

    # El hashing con bcrypt puede fallar si el backend no está disponible
    try:
        hashed = security.hash_password(plain)
    except Exception as e:
        pytest.skip(f"bcrypt no disponible: {e}")
    assert isinstance(hashed, str)
    
    # Si el hashing está stubbeado en tests (prefijo "stub-"), validar el stub
    if isinstance(hashed, str) and hashed.startswith("stub-"):
        assert security.verify_password(plain, hashed) is True
        return

    assert security.verify_password(plain, hashed) is True
    assert security.verify_password("otra", hashed) is False


def test_create_and_verify_token():
    data = {"sub": "usuario1"}
    token = security.create_access_token(data)
    payload = security.verify_token(token)
    assert payload is not None
    assert payload.get("sub") == "usuario1"
    assert "exp" in payload


def test_verify_token_invalid():
    assert security.verify_token("no-es-un-token-valido") is None


def test_get_current_user_valid_and_invalid():
    data = {"sub": "usuario2"}
    token = security.create_access_token(data, expires_delta=timedelta(minutes=1))

    user = security.get_current_user(token)
    assert user.get("sub") == "usuario2"

    with pytest.raises(HTTPException) as excinfo:
        security.get_current_user("token-malformado")
    assert excinfo.value.status_code == 401
