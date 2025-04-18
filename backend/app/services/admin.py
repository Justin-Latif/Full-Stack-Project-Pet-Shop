import sqlite3

DB_PATH = "../data/database.db"

class AdminService:
    """AdminService class using sqlite3"""

    @staticmethod
    def update_application_status(app_id, new_status):
        # Validate status
        if new_status.lower() not in ["approved", "rejected"]:
            return {"error": "Invalid status value. Must be 'approved' or 'rejected'."}

        # Connect to database
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row  # So we can access columns by name
        cursor = conn.cursor()

        # Step 1: Check if application exists
        cursor.execute("SELECT * FROM applications WHERE id = ?", (app_id,))
        application = cursor.fetchone()

        if not application:
            conn.close()
            return {"error": f"Application with ID {app_id} not found"}

        # Step 2: Update application status
        cursor.execute(
            "UPDATE applications SET status = ? WHERE id = ?",
            (new_status.lower(), app_id)
        )
        conn.commit()

        # Step 3: Fetch the updated application (optional, not used in route but useful)
        cursor.execute("SELECT * FROM applications WHERE id = ?", (app_id,))
        updated = cursor.fetchone()
        conn.close()

        return {
            "id": updated["id"],
            "user_id": updated["user_id"],
            "pet_id": updated["pet_id"],
            "status": updated["status"],
            "notes": updated["notes"]
        }
