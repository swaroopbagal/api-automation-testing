def test_get_existing_post_returns_valid_data(api_client):
    response = api_client.get("/posts/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)
    assert data["title"]


def test_get_unknown_post_returns_not_found(api_client):
    response = api_client.get("/posts/999999")

    assert response.status_code == 404
