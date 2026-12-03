def test_update_post_returns_updated_data(api_client):
    payload = {
        "id": 1,
        "title": "Updated API automation title",
        "body": "Updated test body",
        "userId": 1,
    }

    response = api_client.put("/posts/1", payload)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
