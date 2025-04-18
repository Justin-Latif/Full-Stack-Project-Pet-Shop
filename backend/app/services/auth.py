"""AuthService class with SQLite3"""
import sqlite3
from werkzeug.security import check_password_hash
from app.db import get_db_connection  # You'll need to define db_path in your app configuration

class AuthService:
    """AuthService class using SQLite3"""

    def __init__(self):
        pass

    def login(self, username, password):
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Query the database for the user
        cursor.execute("""
            SELECT id, username, password_hash 
            FROM user 
            WHERE username = ?
        """, (username,))
        
        user = cursor.fetchone()
        conn.close()

        if not user or not check_password_hash(user['password_hash'], password):
            return {"error": "Invalid username or password"}, 401

        # Return success response with actual user data
        return {
            "token": f"auth-token-{user['id']}",
            "user_id": user['id'],
            "message": "Login successful"
        }, 200