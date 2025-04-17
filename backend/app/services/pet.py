from app import db
from app.models.user import Pet

class PetService:
    """PetService class"""

    @staticmethod
    def search_pets(breed, location):
        # Stubbed filter logic
        return [
            {"id": 1, "name": "Buddy", "breed": breed or "Labrador",
             "location": location or "CT", "status": "Available"},
            {"id": 2, "name": "Shadow", "breed": breed or "Labrador",
             "location": location or "CT", "status": "Available"}
        ]

    @staticmethod
    def add_pet(data):
        # Return mock confirmation
        return {"message": "Pet profile created", "pet": data}

    @staticmethod
    def update_pet(pet_id, data):
        return {"message": f"Pet profile {pet_id} updated", "updated_data": data}

    @staticmethod
    def get_pet_by_id(pet_id):
        return {
            "id": pet_id,
            "name": "Stubby",
            "breed": "Siamese",
            "age": 2,
            "description": "Sweet cat who loves naps",
            "status": "Available"
        }
