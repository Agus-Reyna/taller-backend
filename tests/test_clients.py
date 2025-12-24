def test_create_list_get_update_delete_client(client):
    # Crear cliente
    create_payload = {"name": "Alicia", "cellphone": "1234567890", "email": "alicia@example.com"}
    create_response = client.post("/clients/", json=create_payload)
    assert create_response.status_code == 201
    created_client = create_response.json()
    client_id = created_client["id"]
    assert created_client["name"] == create_payload["name"]

    # Listar clientes
    list_response = client.get("/clients/")
    assert list_response.status_code == 200
    assert any(c["id"] == client_id for c in list_response.json())

    # Obtener cliente por ID
    get_response = client.get(f"/clients/{client_id}")
    assert get_response.status_code == 200
    assert get_response.json()["email"] == create_payload["email"]

    # Actualizar cliente
    update_payload = {"name": "Alicia Actualizada"}
    update_response = client.patch(f"/clients/{client_id}", json=update_payload)
    assert update_response.status_code == 200
    assert update_response.json()["name"] == "Alicia Actualizada"

    # Eliminar cliente
    delete_response = client.delete(f"/clients/{client_id}")
    assert delete_response.status_code == 204

def test_create_client_duplicate(client):
    # Crear cliente inicial
    client_payload = {"name": "Alicia", "cellphone": "1234567890", "email": "alicia@example.com"}
    response_create_1 = client.post("/clients/", json=client_payload)
    assert response_create_1.status_code == 201

    # Intentar crear el mismo cliente nuevamente (mismo cellphone)
    response_create_2 = client.post("/clients/", json=client_payload)
    assert response_create_2.status_code == 400  # Cellphone already registered

    # Intentar crear cliente con email duplicado
    client_payload_email_dup = {"name": "Alicia2", "cellphone": "0987654321", "email": "alicia@example.com"}
    response_create_3 = client.post("/clients/", json=client_payload_email_dup)
    assert response_create_3.status_code == 400  # Email already registered


def test_get_update_delete_nonexistent_client(client):
    nonexistent_client_id = 9999

    # Obtener cliente inexistente
    response_get = client.get(f"/clients/{nonexistent_client_id}")
    assert response_get.status_code == 404

    # Actualizar cliente inexistente
    response_update = client.patch(f"/clients/{nonexistent_client_id}", json={"name": "NoExiste"})
    assert response_update.status_code == 404

    # Eliminar cliente inexistente
    response_delete = client.delete(f"/clients/{nonexistent_client_id}")
    assert response_delete.status_code == 404

