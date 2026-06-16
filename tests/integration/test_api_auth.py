def test_api_register(client):
    response = client.post("/api/auth/register", json={"email": "integration@example.com", "password": "password"})
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["email"] == "integration@example.com"

def test_api_login(client):
    # Relies on the user created in test_api_register or test_user fixture
    response = client.post("/api/auth/login", json={"email": "tester@example.com", "password": "password"})
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_api_me(client, test_token):
    headers = {"Authorization": f"Bearer {test_token}"}
    response = client.get("/api/users/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == "tester@example.com"
