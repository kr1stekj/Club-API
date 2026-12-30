def test_duplicate_phone_returns_409(client):
    payload = {"name": "Иван Иванов", "phone": "+7 (999) 123-45-67"}
    assert client.post("/clients", json=payload).status_code == 201
    response = client.post("/clients", json={"name": "Пётр", "phone": "79991234567"})
    assert response.status_code == 409


def test_empty_name_returns_422(client):
    response = client.post("/clients", json={"name": "   ", "phone": "+79991234567"})
    assert response.status_code == 422
