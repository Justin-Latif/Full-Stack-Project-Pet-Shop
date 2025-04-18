import sqlite3
from app.db import get_db_connection


class PetService:
    """PetService class using sqlite3"""

    @staticmethod
    def search_pets(breed=None):
        conn = get_db_connection()
        conn.row_factory = sqlite3.Row
        try:
            cursor = conn.cursor()

            query = "SELECT id, name, breed, age, type, is_adopted FROM pets WHERE 1=1"
            params = []

            if breed:
                query += " AND breed = ?"
                params.append(breed)

            cursor.execute(query, params)
            rows = cursor.fetchall()

            return [
                {
                    "id": row["id"],
                    "name": row["name"],
                    "breed": row["breed"],
                    "age": row["age"],
                    "type": row["type"],
                    "status": "Adopted" if row["is_adopted"] else "Available"
                }
                for row in rows
            ]
        finally:
            conn.close()

    @staticmethod
    def add_pet(data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO pets (name, type, breed, age, is_adopted)
                VALUES (?, ?, ?, ?, ?)
            """, (
                data.get("name"),
                data.get("type"),
                data.get("breed"),
                data.get("age"),
                False  # Default to not adopted
            ))

            conn.commit()
            pet_id = cursor.lastrowid

            return {
                "message": "Pet profile created",
                "pet": {
                    "id": pet_id,
                    "name": data.get("name"),
                    "type": data.get("type"),
                    "breed": data.get("breed"),
                    "age": data.get("age"),
                    "status": "Available"
                }
            }
        except sqlite3.Error as e:
            conn.rollback()
            raise RuntimeError(f"Database error: {e}") from e
        finally:
            conn.close()

    @staticmethod
    def update_pet(pet_id, data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()

            fields = []
            values = []

            for key in ["name", "type", "breed", "age", "is_adopted", "adoption_date"]:
                if key in data:
                    fields.append(f"{key} = ?")
                    values.append(data[key])

            values.append(pet_id)

            query = f"UPDATE pets SET {', '.join(fields)} WHERE id = ?"
            cursor.execute(query, values)

            conn.commit()

            return {
                "message": f"Pet profile {pet_id} updated",
                "updated_data": data
            }
        except sqlite3.Error as e:
            conn.rollback()
            raise RuntimeError(f"Database error: {e}") from e
        finally:
            conn.close()

    @staticmethod
    def get_pet_by_id(pet_id):
        conn = get_db_connection()
        conn.row_factory = sqlite3.Row
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM pets WHERE id = ?", (pet_id,))
            row = cursor.fetchone()

            if not row:
                return {"error": f"Pet with ID {pet_id} not found"}

            return {
                "id": row["id"],
                "name": row["name"],
                "type": row["type"],
                "breed": row["breed"],
                "age": row["age"],
                "status": "Adopted" if row["is_adopted"] else "Available",
                "adoption_date": row["adoption_date"],
                "owner_id": row["owner_id"]
            }
        finally:
            conn.close()
