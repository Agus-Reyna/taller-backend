def create_test_client_for_vehicle(client):
    # Crear cliente de ejemplo para asociar el vehículo
    client_payload = {"name": "Roberto", "cellphone": "0987654321", "email": "roberto@example.com"}
    created_client = client.post("/clients/", json=client_payload).json()
    return created_client

def test_create_list_get_update_delete_vehicle(client):
    created_client = create_test_client_for_vehicle(client)
    client_id = created_client["id"]

    # Crear vehículo asociado al cliente
    vehicle_payload = {"client_id": client_id, "brand": "Toyota", "model": "Corolla", "year": 2020, "plate": "ABC123"}
    create_response = client.post("/vehicles/", json=vehicle_payload)
    assert create_response.status_code == 201
    created_vehicle = create_response.json()
    vehicle_id = created_vehicle["id"]

    # Listar vehículos
    list_response = client.get("/vehicles/")
    assert list_response.status_code == 200
    assert any(v["id"] == vehicle_id for v in list_response.json())

    # Obtener vehículo por ID
    get_response = client.get(f"/vehicles/{vehicle_id}")
    assert get_response.status_code == 200
    assert get_response.json()["plate"] == "ABC123"

    # Actualizar vehículo
    update_payload = {"brand": "Toyota Actualizado"}
    update_response = client.patch(f"/vehicles/{vehicle_id}", json=update_payload)
    assert update_response.status_code == 200
    assert update_response.json()["brand"] == "Toyota Actualizado"

    # Eliminar vehículo
    delete_response = client.delete(f"/vehicles/{vehicle_id}")
    assert delete_response.status_code == 204

def test_create_vehicle_nonexistent_client(client):
    vehicle_payload = {"client_id": 9999, "brand": "Ford", "model": "Focus", "year": 2015, "plate": "XYZ999"}
    response = client.post("/vehicles/", json=vehicle_payload)
    assert response.status_code == 404  # Client not found


def test_create_vehicle_duplicate_plate(client):
    # Crear cliente y vehículo inicial
    client_payload = {"name": "Test", "cellphone": "1111111", "email": "test@example.com"}
    created_client = client.post("/clients/", json=client_payload).json()

    vehicle_payload = {"client_id": created_client["id"], "brand": "Ford", "model": "Fiesta", "year": 2015, "plate": "PLT001"}
    client.post("/vehicles/", json=vehicle_payload)

    # Intentar crear vehículo con misma patente
    response_duplicate = client.post("/vehicles/", json=vehicle_payload)
    assert response_duplicate.status_code == 400  # Plate already registered


def test_get_update_delete_nonexistent_vehicle(client):
    nonexistent_vehicle_id = 9999

    response_get = client.get(f"/vehicles/{nonexistent_vehicle_id}")
    assert response_get.status_code == 404

    response_update = client.patch(f"/vehicles/{nonexistent_vehicle_id}", json={"brand": "NoExiste"})
    assert response_update.status_code == 404

    response_delete = client.delete(f"/vehicles/{nonexistent_vehicle_id}")
    assert response_delete.status_code == 404
