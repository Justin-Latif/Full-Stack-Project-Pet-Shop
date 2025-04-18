import json

def test_get_pet(client):
    """Test retrieving a pet by ID (should exist from seed data)"""
    response = client.get('/api/pet/1')  # Buddy
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == 1
    assert data["name"] == "Buddy"
    assert "species" in data or "type" in data  # depending on your actual key

def test_add_pet(client):
    """Test adding a new pet"""
    payload = {
        "name": "Mittens",
        "species": "Cat",
        "breed": "Tabby",
        "age": 2
    }
    response = client.post(
        '/api/pet/',
        data=json.dumps(payload),
        content_type='application/json'
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["message"] == "Pet profile created"
    assert data["pet"]["name"] == payload["name"]
    assert data["pet"]["breed"] == payload["breed"]
    assert data["pet"]["age"] == payload["age"]
    assert data["pet"]["species"] == payload["species"]
    assert data["pet"]["status"] == "Available"

def test_update_pet(client):
    """Test updating an existing pet"""
    payload = {"name": "Leo", "species": "Dog"}
    response = client.put('/api/pet/1', data=json.dumps(payload), content_type='application/json')
    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Pet profile 1 updated"
    assert "updated_data" in data
    assert data["updated_data"]["name"] == "Leo"

def test_search_pets(client):
    """Test searching for pets by breed"""
    response = client.get('/api/pet/search?breed=Labrador')
    assert response.status_code == 200
    data = response.get_json()
    assert "results" in data
    assert isinstance(data["results"], list)
    if data["results"]:
        assert "breed" in data["results"][0]
        assert data["results"][0]["breed"] == "Labrador"
