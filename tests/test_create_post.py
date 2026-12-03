def test_create_post_returns_created_resource(api_client):
    payload = {
        "title": "API automation testing",
        "body": "Created by Python Requests and PyTest",
        "userId": 1,
    }

    response = api_client.post("/posts", payload)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data
