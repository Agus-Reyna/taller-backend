from datetime import datetime, timezone

def create_test_client_and_vehicle(client):
    # Crear cliente y vehículo de prueba
    client_payload = {"name": "Carla", "cellphone": "5551234", "email": "carla@example.com"}
    client_response = client.post("/clients/", json=client_payload)
    created_client = client_response.json()

    vehicle_payload = {
        "client_id": created_client["id"],
        "brand": "Honda",
        "model": "Civic",
        "year": 2018,
        "plate": "XYZ789"
    }
    vehicle_response = client.post("/vehicles/", json=vehicle_payload)
    created_vehicle = vehicle_response.json()

    return created_client, created_vehicle


def test_create_list_get_update_delete_appointment(client):
    created_client, created_vehicle = create_test_client_and_vehicle(client)

    # Crear appointment
    appointment_datetime = datetime.now(timezone.utc).isoformat()
    appointment_payload = {
        "vehicle_id": created_vehicle["id"],
        "date_time": appointment_datetime
    }
    create_response = client.post("/appointments/", json=appointment_payload)
    assert create_response.status_code == 201
    created_appointment = create_response.json()
    appointment_id = created_appointment["id"]

    # Listar appointments
    list_response = client.get("/appointments/")
    assert list_response.status_code == 200
    assert any(a["id"] == appointment_id for a in list_response.json())

    # Obtener appointment por ID
    get_response = client.get(f"/appointments/{appointment_id}")
    assert get_response.status_code == 200

    # Actualizar estado del appointment
    update_response = client.patch(f"/appointments/{appointment_id}", json={"status": "done"})
    assert update_response.status_code == 200
    assert update_response.json()["status"] == "done"

    # Eliminar appointment
    delete_response = client.delete(f"/appointments/{appointment_id}")
    assert delete_response.status_code == 204


def test_create_appointment_nonexistent_vehicle(client):
    appointment_payload = {"vehicle_id": 9999, "date_time": "2025-01-01T10:00:00"}
    response = client.post("/appointments/", json=appointment_payload)
    assert response.status_code == 404  # Auto no encontrado


def test_update_delete_nonexistent_appointment(client):
    nonexistent_appointment_id = 9999

    response_update = client.patch(f"/appointments/{nonexistent_appointment_id}", json={"status": "done"})
    assert response_update.status_code == 404

    response_delete = client.delete(f"/appointments/{nonexistent_appointment_id}")
    assert response_delete.status_code == 404
