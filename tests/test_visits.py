def create_client(client, phone="+79990000002"):
    response = client.post("/clients", json={"name": "Тестовый клиент", "phone": phone})
    assert response.status_code == 201
    return response.json()["id"]


def test_visit_decreases_sessions_and_exhaustion_returns_400(client):
    client_id = create_client(client)
    bought = client.post(f"/clients/{client_id}/memberships", json={"plan_id": 1})
    assert bought.status_code == 201

    first_visit = client.post(f"/clients/{client_id}/visits")
    assert first_visit.status_code == 201
    assert first_visit.json()["remaining_sessions"] == 0

    second_visit = client.post(f"/clients/{client_id}/visits")
    assert second_visit.status_code == 400
    assert second_visit.json()["detail"] == "Нет активного абонемента"


def test_unlimited_membership_does_not_decrease(client):
    client_id = create_client(client, phone="+79990000003")
    bought = client.post(f"/clients/{client_id}/memberships", json={"plan_id": 3})
    assert bought.status_code == 201
    assert bought.json()["remaining_sessions"] is None

    visit = client.post(f"/clients/{client_id}/visits")
    assert visit.status_code == 201
    assert visit.json()["remaining_sessions"] is None


def test_visits_history_is_returned_newest_first(client):
    client_id = create_client(client, phone="+79990000004")
    client.post(f"/clients/{client_id}/memberships", json={"plan_id": 2})
    client.post(f"/clients/{client_id}/visits")
    client.post(f"/clients/{client_id}/visits")

    response = client.get(f"/clients/{client_id}/visits")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["id"] > response.json()[1]["id"]
