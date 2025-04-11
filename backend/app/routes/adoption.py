from flask import Blueprint, request, jsonify
from app.services.adoption import AdoptionService

adoption_bp = Blueprint('adoption', __name__)

# View all submitted applications
@adoption_bp.route('/applications', methods=['GET'])
def get_all_applications():
    applications = AdoptionService.get_all_applications()
    return {'applications': applications}, 200

# Submit an application
@adoption_bp.route('/application', methods=['POST'])
def submit_application():
    data = request.get_json()
    result = AdoptionService.submit_application(data)

    if not result:
        return jsonify({"error": "Application could not be submitted"})

    return {'message': 'Application submitted'}, 201

# Check Application Status
@adoption_bp.route('/status/<int:user_id>', methods=['GET'])
def check_application_status(user_id):
    status = AdoptionService.get_application_status_by_user(user_id)
    if status is None:
        return {'error': 'No application found for this user'}, 404
    return {'user_id': user_id, 'status': status}, 200
