from flask import Blueprint, request, jsonify
from app.services.user import UserService

user_bp = Blueprint('user', __name__)


@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = UserService.get_user_profile(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200


# update user info
@user_bp.route('/update/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()

    success = UserService.update_user_profile(user_id, data)
    if not success:
        return jsonify({"error": "User not found"}), 404
 
    return jsonify({"message": "User info updated"}), 200


@user_bp.route('/delete/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    success = UserService.delete_user_account(user_id)
    if not success:
        return jsonify({"error": "User not found"}), 200
    
    return jsonify({"message": "User deleted succesfully"}), 400
    

    
