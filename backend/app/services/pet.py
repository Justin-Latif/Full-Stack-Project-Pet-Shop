import sqlite3
from datetime import datetime

DB_PATH = "../data/database.db"

class PetService:
    """PetService class using sqlite3"""

    @staticmethod
    def search_pets(breed=None, location=None):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # You don't have a 'location' field in your Pet model, so this will be skipped unless added
        query = "SELECT id, name, breed, age, species, is_adopted FROM pets WHERE 1=1"
        params = []

        if breed:
            query += " AND breed = ?"
            params.append(breed)

        # Optional: if you want to use location, you'll need to add that field to your schema
        if location:
            query += " AND location = ?"
            params.append(location)

        cursor.execute(query, params)
        rows = cursor.fetchall()

        pets = [
            {
                "id": row["id"],
                "name": row["name"],
                "breed": row["breed"],
                "age": row["age"],
                "species": row["species"],
                "status": "Adopted" if row["is_adopted"] else "Available"
            }
            for row in rows
        ]

        conn.close()
        return pets

    @staticmethod
    def add_pet(data):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO pets (name, species, breed, age, is_adopted)
            VALUES (?, ?, ?, ?, ?)
        """, (
            data.get("name"),
            data.get("species"),
            data.get("breed"),
            data.get("age"),
            False  # Default to not adopted
        ))

        conn.commit()
        pet_id = cursor.lastrowid
        conn.close()

        return {
            "message": "Pet profile created",
            "pet": {
                "id": pet_id,
                "name": data.get("name"),
                "species": data.get("species"),
                "breed": data.get("breed"),
                "age": data.get("age"),
                "status": "Available"
            }
        }

    @staticmethod
    def update_pet(pet_id, data):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        fields = []
        values = []

        for key in ["name", "species", "breed", "age", "is_adopted", "adoption_date"]:
            if key in data:
                fields.append(f"{key} = ?")
                values.append(data[key])

        values.append(pet_id)

        query = f"UPDATE pets SET {', '.join(fields)} WHERE id = ?"
        cursor.execute(query, values)

        conn.commit()
        conn.close()

        return {
            "message": f"Pet profile {pet_id} updated",
            "updated_data": data
        }

    @staticmethod
    def get_pet_by_id(pet_id):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM pets WHERE id = ?", (pet_id,))
        row = cursor.fetchone()
        conn.close()

        if not row:
            return {"error": f"Pet with ID {pet_id} not found"}

        return {
            "id": row["id"],
            "name": row["name"],
            "species": row["species"],
            "breed": row["breed"],
            "age": row["age"],
            "status": "Adopted" if row["is_adopted"] else "Available",
            "adoption_date": row["adoption_date"],
            "owner_id": row["owner_id"]
        }
