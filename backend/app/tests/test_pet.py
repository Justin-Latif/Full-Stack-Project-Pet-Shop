import json
from app.services.pet import PetService

def test_pet_service_search_pets_returns_list():
    results = PetService.search_pets("Labrador", "CT")
    assert isinstance(results, list)
    assert all("breed" in pet and "location" in pet for pet in results)

def test_pet_service_add_pet_returns_confirmation():
    pet_data = {"name": "Milo", "breed": "Poodle", "age": 1}
    result = PetService.add_pet(pet_data)
    assert result["message"] == "Pet profile created"
    assert result["pet"] == pet_data

def test_pet_service_update_pet_returns_updated_data():
    data = {"name": "Fluffy"}
    result = PetService.update_pet(3, data)
    assert result["message"] == "Pet profile 3 updated"
    assert result["updated_data"] == data

def test_pet_service_get_pet_by_id_returns_data():
    pet = PetService.get_pet_by_id(10)
    assert pet["id"] == 10
    assert "name" in pet and "breed" in pet

def test_get_pet(client):
    response = client.get('/pets/1')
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
    response = client.post('/pets/', data=json.dumps(payload), content_type='application/json')
    assert response.status_code == 201
    data = response.get_json()
    assert data["message"] == "Pet profile created"
    assert data["pet"] == payload

def test_update_pet(client):
    payload = {"name": "Leo"}
    response = client.put('/pets/1', data=json.dumps(payload), content_type='application/json')
    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Pet profile 1 updated"

def test_search_pets(client):
    response = client.get('/pets/search?breed=Beagle&location=NY')
    assert response.status_code == 200
    data = response.get_json()
    assert "results" in data
    assert isinstance(data["results"], list)
