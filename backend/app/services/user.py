from app import db
from app.models.user import User


class UserService:
    """UserService class"""

    # Mock user "database"
    mock_users = {
        1: {
            "id": 1,
            "username": "bryan_2204",
            "email": "bryan.a.martinez@uconn.edu",
            "password": "password"  # (would normally be hashed)
        }
    }

    @staticmethod
    def get_user_profile(user_id):
        user = User.query.get(user_id)
        if not user:
            return None
        return {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"]
        }

    @staticmethod
    def update_user_profile(user_id, data):
        user = UserService.mock_users.get(user_id)
        if not user:
            return False

        user["username"] = data.get("username", user["username"])
        user["email"] = data.get("email", user["email"])

        return True

    @staticmethod
    def delete_user_account(user_id):
        if user_id not in UserService.mock_users:
            return False

        del UserService.mock_users[user_id]
        return True
