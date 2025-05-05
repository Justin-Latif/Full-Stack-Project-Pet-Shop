"""AuthService class with SQLite3"""
from werkzeug.security import check_password_hash
from app.db import get_db_connection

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
            FROM users
            WHERE username = ?
        """, (username,))
        user = cursor.fetchone()
        conn.close()
        if not user or not check_password_hash(user['password_hash'], password):
            return {"error": "Invalid username or password"}, 401
        # Return success response with actual user data


        if(username == 'admin'):
            return {
                "token": f"auth-toke-{user['id']}",
                "user_id": user['id'],
                "message": "Login succesful",
                "admin": True
            }, 200
        
        return {
            "token": f"auth-token-{user['id']}",
            "user_id": user['id'],
            "message": "Login successful"
        }, 200
