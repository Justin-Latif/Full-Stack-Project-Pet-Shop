from flask import Blueprint, request, jsonify
from app.services.admin import AdminService

admin_bp = Blueprint('admin', __name__)

# Approve or reject an application
@admin_bp.route('/application/<int:app_id>', methods=['PUT'])
def update_application_status(app_id):
    """
    Update the status of a specific adoption application
    ---
    tags:
      - Admin
    parameters:
      - name: app_id
        in: path
        type: integer
        required: true
        description: The ID of the adoption application to update
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - status
          properties:
            status:
              type: string
              description: New status of the application
              enum: [approved, rejected]
              example: "approved"
    responses:
      200:
        description: Application status successfully updated
        schema:
          type: object
          properties:
            message:
              type: string
              example: "Application status updated"
      404:
        description: Application not found or update failed
        schema:
          type: object
          properties:
            error:
              type: string
              example: "Application with ID 7 not found"
    """
    data = request.get_json()
    new_status = data.get('status')  # should be either 'approved' or 'rejected'
    result = AdminService.update_application_status(app_id, new_status)

    if "error" in result:
        return jsonify(result), 404

    return jsonify({'message': 'Application status updated'}), 200
