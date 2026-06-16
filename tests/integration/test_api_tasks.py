def test_api_create_and_get_task(client, test_token):
    headers = {"Authorization": f"Bearer {test_token}"}
    
    # First create a project
    proj_res = client.post("/api/projects", json={"name": "Task Proj"}, headers=headers)
    assert proj_res.status_code == 201
    proj_id = proj_res.json()["id"]

    # Now create a task
    task_res = client.post(f"/api/projects/{proj_id}/tasks", json={"title": "API Task"}, headers=headers)
    assert task_res.status_code == 201
    task_id = task_res.json()["id"]

    # Get the task
    get_res = client.get(f"/api/tasks/{task_id}", headers=headers)
    assert get_res.status_code == 200
    assert get_res.json()["title"] == "API Task"
    assert get_res.json()["project_id"] == proj_id
