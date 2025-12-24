def test_register_and_login(client):
    # Registrar un usuario (POST /auth/register)
    register_payload = {
        "email": "test@example.com", 
        "password": "secret", 
        "full_name": "Usuario de prueba"
    }
    register_response = client.post("/auth/register", json=register_payload)
    assert register_response.status_code == 201
    registered_user = register_response.json()
    assert registered_user["email"] == register_payload["email"]

    # Iniciar sesión con el usuario creado (POST /auth/login)
    login_payload = {"email": "test@example.com", "password": "secret"}
    login_response = client.post("/auth/login", json=login_payload)
    assert login_response.status_code == 200
    login_data = login_response.json()
    assert "access_token" in login_data
    assert login_data["user"]["email"] == register_payload["email"]