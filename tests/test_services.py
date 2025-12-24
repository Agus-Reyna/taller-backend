def create_test_appointment_for_service(client):
    # Crear cliente y vehículo y una cita asociada
    client_payload = {"name": "Dario", "cellphone": "7777777", "email": "dario@example.com"}
    created_client = client.post("/clients/", json=client_payload).json()
    vehicle_payload = {
        "client_id": created_client["id"], 
        "brand": "Ford", 
        "model": "Fiesta", 
        "year": 2015, 
        "plate": "SRV001"
    }
    created_vehicle = client.post("/vehicles/", json=vehicle_payload).json()
    appointment_payload = {"vehicle_id": created_vehicle["id"], "date_time": "2025-01-01T10:00:00"}
    created_appointment = client.post("/appointments/", json=appointment_payload).json()
    return created_appointment

def test_create_list_get_update_delete_service(client):
    created_appointment = create_test_appointment_for_service(client)

    # Crear servicio
    service_payload = {
        "appointment_id": created_appointment["id"],
        "description": "Cambio de aceite",
        "price": 50.0
    }
    create_response = client.post("/services/", json=service_payload)
    assert create_response.status_code == 201
    created_service = create_response.json()
    service_id = created_service["id"]

    # Listar servicios
    list_response = client.get("/services/")
    assert list_response.status_code == 200
    assert any(s["id"] == service_id for s in list_response.json())

    # Obtener servicio por ID
    get_response = client.get(f"/services/{service_id}")
    assert get_response.status_code == 200

    # Actualizar servicio
    update_payload = {"description": "Rotación de neumáticos"}
    update_response = client.patch(f"/services/{service_id}", json=update_payload)
    assert update_response.status_code == 200
    assert update_response.json()["description"] == "Rotación de neumáticos"

    # Eliminar servicio
    delete_response = client.delete(f"/services/{service_id}")
    assert delete_response.status_code == 204


def test_create_service_nonexistent_appointment(client):
    service_payload = {"appointment_id": 9999, "description": "No existe", "price": 100.0}
    response = client.post("/services/", json=service_payload)
    assert response.status_code == 404  # Appointment no encontrado


def test_update_delete_nonexistent_service(client):
    nonexistent_service_id = 9999

    response_update = client.patch(f"/services/{nonexistent_service_id}", json={"description": "No existe"})
    assert response_update.status_code == 404

    response_delete = client.delete(f"/services/{nonexistent_service_id}")
    assert response_delete.status_code == 404
