from flask import Blueprint, request, jsonify
from app.services.auth import AuthService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/api/login', methods=['POST'])
def login_user():
    """
    User login stub
    ---
    parameters:
      - name: credentials
        in: body
        required: true
        schema:
          type: object
          properties:
            username:
              type: string
            password:
              type: string
          required:
            - username
            - password
    responses:
      200:
        description: Login successful
        schema:
          type: object
          properties:
            token:
              type: string
            user_id:
              type: integer
      400:
        description: Missing username or password
      401:
        description: Invalid credentials
    """
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400
    
    response, status_code = AuthService.login(username, password)
    return jsonify(response), status_code
