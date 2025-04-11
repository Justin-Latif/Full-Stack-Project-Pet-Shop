from flask import Blueprint, request, jsonify
from app.services.auth import AuthService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/api/login', methods=['POST'])
def login_user():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    auth_service = AuthService()  # Create an instance
    response, status_code = auth_service.login(username, password)  # Call on instance
    return jsonify(response), status_code
    
