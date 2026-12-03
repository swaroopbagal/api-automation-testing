def test_delete_post_returns_success(api_client):
    response = api_client.delete("/posts/1")

    assert response.status_code == 200
