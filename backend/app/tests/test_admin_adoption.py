# -------------------------
# Adoption Route Test Cases
# -------------------------

def test_get_all_applications(client):
    response = client.get('/api/adoption/applications')
    assert response.status_code == 200
    assert 'applications' in response.get_json()
    assert len(response.get_json()['applications']) >= 2  # Expecting at least 2 from sample data


def test_submit_application(client):
    test_data = {
        'user_id': 2,     # john_doe
        'pet_id': 2,      # Whiskers
        'notes': 'Already adopted a pet before.'
    }
    response = client.post('/api/adoption/application', json=test_data)
    assert response.status_code == 201
    assert 'message' in response.get_json()


def test_check_application_status_existing_user(client):
    user_id = 2  # john_doe
    response = client.get(f'/api/adoption/status/{user_id}')
    assert response.status_code == 200
    assert 'status' in response.get_json()
    assert response.get_json()['status'] == 'pending'


def test_check_application_status_nonexistent_user(client):
    response = client.get('/api/adoption/status/999')
    assert response.status_code == 404
    assert 'error' in response.get_json()

# -----------------------
# Admin Route Test Cases
# -----------------------

def test_update_application_status_success(client):
    app_id = 1  # Existing application for john_doe
    response = client.put(f'/api/admin/application/{app_id}', json={'status': 'approved'})
    assert response.status_code == 200
    assert response.get_json()['message'] == 'Application status updated'

    # Optional: follow-up check that it was really updated
    verify = client.get('/api/adoption/applications')
    updated_app = next((app for app in verify.get_json()['applications'] 
                        if app['id'] == app_id), None)
    assert updated_app is not None
    assert updated_app['status'] == 'approved'


def test_update_application_status_invalid_status(client):
    app_id = 1
    response = client.put(f'/api/admin/application/{app_id}', json={'status': 'maybe'})
    assert response.status_code == 404  # Your service treats invalid status as failure
    assert 'error' in response.get_json()


def test_update_application_status_nonexistent_app(client):
    app_id = 999
    response = client.put(f'/api/admin/application/{app_id}', json={'status': 'approved'})
    assert response.status_code == 404
    assert 'error' in response.get_json()
