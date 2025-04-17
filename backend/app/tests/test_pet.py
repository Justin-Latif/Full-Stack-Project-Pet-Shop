import json

def test_get_pet(client):
    response = client.get('/api/pet/1')
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == 1
    assert "name" in data

def test_add_pet(client):
    payload = {
        "name": "Mittens",
        "breed": "Tabby",
        "age": 2
    }
    response = client.post('/api/pet/', data=json.dumps(payload), content_type='application/json')
    assert response.status_code == 201
    data = response.get_json()
    assert data["message"] == "Pet profile created"
    assert data["pet"] == payload

def test_update_pet(client):
    payload = {"name": "Leo"}
    response = client.put('/api/pet/1', data=json.dumps(payload), content_type='application/json')
    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Pet profile 1 updated"
    assert "updated_data" in data

def test_search_pets(client):
    response = client.get('/api/pet/search?breed=Beagle&location=NY')
    assert response.status_code == 200
    data = response.get_json()
    assert "results" in data
    assert isinstance(data["results"], list)
