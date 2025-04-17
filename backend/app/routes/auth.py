from flask import Blueprint, request, jsonify
from app.services.auth import AuthService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login_user():
    """
    Authenticate a user and return a login token or error
    ---
    tags:
      - Authentication
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - username
            - password
          properties:
            username:
              type: string
              example: "johndoe"
            password:
              type: string
              example: "SecurePassword123"
    responses:
      200:
        description: Successful authentication
        schema:
          type: object
          properties:
            token:
              type: string
              example: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
            user_id:
              type: integer
              example: 42
            message:
              type: string
              example: "Login successful (stub)"
      400:
        description: Missing username or password
        schema:
          type: object
          properties:
            error:
              type: string
              example: "Username and password are required"
      401:
        description: Invalid credentials
        schema:
          type: object
          properties:
            error:
              type: string
              example: "Invalid username or password"
    """
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    auth_service = AuthService()  # Create an instance
    response, status_code = auth_service.login(username, password)  # Call on instance
    return jsonify(response), status_code
