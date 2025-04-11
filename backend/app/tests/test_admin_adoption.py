
import pytest
from flask import Flask, json
from app.routes.adoption import adoption_bp
from app.routes.admin import admin_bp
from app.services.adoption import AdoptionService

@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(adoption_bp)
    app.register_blueprint(admin_bp)
    with app.test_client() as client:
        yield client

# -------------------------
# Adoption Route Test Cases
# -------------------------

def test_get_all_applications(client):
    response = client.get('/applications')
    assert response.status_code == 200
    assert 'applications' in response.get_json()

def test_submit_application(client):
    test_data = {
        'user_id': 103,
        'pet_id': 203,
        'notes': 'Has experience with cats.'
    }
    response = client.post('/application', json=test_data)
    assert response.status_code == 201
    assert response.get_json()['message'] == 'Application submitted'

def test_check_application_status_existing_user(client):
    user_id = 101
    response = client.get(f'/status/{user_id}')
    assert response.status_code == 200
    assert 'status' in response.get_json()

def test_check_application_status_nonexistent_user(client):
    response = client.get('/status/999')
    assert response.status_code == 404
    assert 'error' in response.get_json()

# -----------------------
# Admin Route Test Cases
# -----------------------

def test_update_application_status_success(client):
    app_id = 1
    response = client.put(f'/application/{app_id}', json={'status': 'approved'})
    assert response.status_code == 200
    assert response.get_json()['message'] == 'Application status updated'

def test_update_application_status_invalid_status(client):
    app_id = 1
    response = client.put(f'/application/{app_id}', json={'status': 'maybe'})
    assert response.status_code == 200
    assert 'error' in response.get_json()

def test_update_application_status_nonexistent_app(client):
    app_id = 999
    response = client.put(f'/application/{app_id}', json={'status': 'approved'})
    assert response.status_code == 200
    assert 'error' in response.get_json()
