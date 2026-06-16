def test_api_create_project(client, test_token):
    headers = {"Authorization": f"Bearer {test_token}"}
    response = client.post("/api/projects", json={"name": "API Project"}, headers=headers)
    assert response.status_code == 201
    assert response.json()["name"] == "API Project"

def test_api_get_projects(client, test_token):
    headers = {"Authorization": f"Bearer {test_token}"}
    client.post("/api/projects", json={"name": "API Project 1"}, headers=headers)
    response = client.get("/api/projects", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) >= 1
