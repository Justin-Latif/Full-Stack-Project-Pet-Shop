import json

def test_get_user_success(client):
    response = client.get('/api/user/1')  # admin
    assert response.status_code == 200
    data = response.get_json()
    assert data["username"] == "admin"  # updated to match seed

def test_get_user_not_found(client):
    response = client.get('/api/user/999')  # unlikely to exist
    assert response.status_code == 404

def test_update_user_success(client):
    payload = {
        "username": "admin_updated",
        "email": "updated_admin@petadopt.com"
    }
    response = client.put('/api/user/update/1',
                          data=json.dumps(payload),
                          content_type='application/json')
    assert response.status_code == 200

    # Optional: confirm update
    verify = client.get('/api/user/1').get_json()
    assert verify["username"] == "admin_updated"
    assert verify["email"] == "updated_admin@petadopt.com"

def test_update_user_not_found(client):
    payload = {
        "username": "ghost"
    }
    response = client.put('/api/user/update/999',
                          data=json.dumps(payload),
                          content_type='application/json')
    assert response.status_code == 404

def test_delete_user_success(client):
    response = client.delete('/api/user/delete/3')  # jane_smith
    assert response.status_code == 200

    # Optional: verify deletion
    followup = client.get('/api/user/3')
    assert followup.status_code == 404

def test_delete_user_not_found(client):
    response = client.delete('/api/user/delete/999')
    assert response.status_code == 404
