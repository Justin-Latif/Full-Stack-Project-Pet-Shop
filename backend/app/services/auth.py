"""AuthService class"""
from app import db
from app.models.user import User
from werkzeug.security import check_password_hash

class AuthService:
    """AuthService class"""

    def __init__(self):
        pass

    def login(self, username, password):
        # Query the database for the user
        user = User.query.filter_by(username=username).first()

        if not user or not check_password_hash(user.password_hash, password):
            return {"error": "Invalid username or password"}, 401

        # Return success response with actual user data
        return {
            "token": f"auth-token-{user.id}",
            "user_id": user.id,
            "message": "Login successful"
        }, 200