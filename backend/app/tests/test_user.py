import json

def test_get_user_success(client):
    response = client.get('/api/user/1')
    assert response.status_code == 200
    data = response.get_json()
    assert data["username"] == "bryan_2204"

def test_get_user_not_found(client):
    response = client.get('/api/user/999')
    assert response.status_code == 404

def test_update_user_success(client):
    payload = {
        "username": "new_username",
        "email": "new_email@example.com"
    }
    response = client.put('/api/user/update/1',
                          data=json.dumps(payload),
                          content_type='application/json')
    assert response.status_code == 200

def test_update_user_not_found(client):
    payload = {
        "username": "should_not_update"
    }
    response = client.put('/api/user/update/999',
                          data=json.dumps(payload),
                          content_type='application/json')
    assert response.status_code == 404

def test_delete_user_success(client):
    response = client.delete('/api/user/delete/1')
    assert response.status_code == 200

def test_delete_user_not_found(client):
    response = client.delete('/api/user/delete/999')
    assert response.status_code == 404
