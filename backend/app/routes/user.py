from flask import Blueprint, request, jsonify
from app.services.user import UserService

user_bp = Blueprint('user', __name__)


@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    Retrieve a user's profile information
    ---
    tags:
      - User
    parameters:
      - name: user_id
        in: path
        type: integer
        required: true
        description: ID of the user to retrieve
    responses:
      200:
        description: User profile retrieved successfully
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 4
            name:
              type: string
              example: "FirstName LastName"
            email:
              type: string
              example: "FirstName@example.com"
      404:
        description: User not found
        schema:
          type: object
          properties:
            error:
              type: string
              example: "User not found"
    """
    user = UserService.get_user_profile(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200


# update user info
@user_bp.route('/update/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """
    Update a user's profile information
    ---
    tags:
      - User
    parameters:
      - name: user_id
        in: path
        type: integer
        required: true
        description: ID of the user to update
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
              example: "FirstName LastName"
            email:
              type: string
              example: "FirstName@example.com"
    responses:
      200:
        description: User profile updated successfully
        schema:
          type: object
          properties:
            message:
              type: string
              example: "User info updated"
      404:
        description: User not found
        schema:
          type: object
          properties:
            error:
              type: string
              example: "User not found"
    """
    data = request.get_json()

    success = UserService.update_user_profile(user_id, data)
    if not success:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"message": "User info updated"}), 200


@user_bp.route('/delete/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """
    Delete a user's account
    ---
    tags:
      - User
    parameters:
      - name: user_id
        in: path
        type: integer
        required: true
        description: ID of the user to delete
    responses:
      200:
        description: User account deleted successfully
        schema:
          type: object
          properties:
            message:
              type: string
              example: "User deleted successfully"
      404:
        description: User not found
        schema:
          type: object
          properties:
            error:
              type: string
              example: "User not found"
    """
    success = UserService.delete_user_account(user_id)
    if not success:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"message": "User deleted successfully"}), 200
