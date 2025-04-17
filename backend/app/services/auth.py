"""AuthService class"""
class AuthService:
    """AuthService class"""

    def __init__(self):
        pass

    # Mock user database
    MOCK_USERS = {
        "admin": {"password": "admin123", "user_id": 1},
        "user": {"password": "password", "user_id": 2}
    }

    def login(self, username, password):

        # Check if user exists in mock data
        user = AuthService.MOCK_USERS.get(username)

        if not user or user['password'] != password:
            return {"error": "Invalid username or password"}, 401

        # Return mock success response
        return {
            "token": f"mock-token-{username}",
            "user_id": user['user_id'],
            "message": "Login successful (stub)"
        }, 200
    