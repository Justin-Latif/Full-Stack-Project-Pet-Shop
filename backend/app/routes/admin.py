from flask import Blueprint, request, jsonify
from app.services.admin import AdminService

admin_bp = Blueprint('admin', __name__)

# Approve or reject an application
@admin_bp.route('/application/<int:app_id>', methods=['PUT'])
def update_application_status(app_id):
    data = request.get_json()
    new_status = data.get('status')  # should be either 'approved' or 'rejected'
    result = AdminService.update_application_status(app_id, new_status)

    if not result:
        return jsonify({"error": "Application could not be updated"})

    return {'message': 'Application status updated'}, 200
