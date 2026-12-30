def create_client(client):
    response = client.post("/clients", json={"name": "Тестовый клиент", "phone": "+79990000001"})
    assert response.status_code == 201
    return response.json()["id"]


def test_second_active_membership_returns_409(client):
    client_id = create_client(client)
    first = client.post(f"/clients/{client_id}/memberships", json={"plan_id": 2})
    assert first.status_code == 201
    second = client.post(f"/clients/{client_id}/memberships", json={"plan_id": 1})
    assert second.status_code == 409
