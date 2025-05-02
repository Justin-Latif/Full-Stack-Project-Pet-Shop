from flask import Blueprint, request, jsonify
from app.services.adoption import AdoptionService

adoption_bp = Blueprint('adoption', __name__)

@adoption_bp.route('/applications', methods=['GET'])
def get_all_applications():
    """
    Retrieve all submitted adoption applications
    ---
    tags:
      - Adoption
    responses:
      200:
        description: List of all submitted applications
        schema:
          type: object
          properties:
            applications:
              type: array
              items:
                type: object
                properties:
                  id:
                    type: integer
                    example: 12
                  user_id:
                    type: integer
                    example: 4
                  animal_id:
                    type: integer
                    example: 7
                  status:
                    type: string
                    example: "pending"
    """
    applications = AdoptionService.get_all_applications()
    return {'applications': applications}, 200

@adoption_bp.route('/application', methods=['POST'])
def submit_application():
    """
    Submit a new adoption application
    ---
    tags:
      - Adoption
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - user_id
            - pet_id
            - applicant_name
            - applicant_email
          properties:
            user_id:
              type: integer
              example: 3
            pet_id:
              type: integer
              example: 10
            applicant_name:
              type: string
              example: "John Doe"
            applicant_email:
              type: string
              example: "john@example.com"
            applicant_phone:
              type: string
              example: "555-123-4567"
            applicant_address:
              type: string
              example: "123 Main St"
    responses:
      201:
        description: Application submitted successfully
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 3
            user_id:
              type: integer
              example: 101
            pet_id:
              type: integer
              example: 202
            status:
              type: string
              example: "pending"
      400:
        description: Submission failed due to invalid input
        schema:
          type: object
          properties:
            error:
              type: string
              example: "Missing required field: applicant_name"
    """
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['user_id', 'pet_id', 'applicant_name', 'applicant_email']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400

    # Remove the animal_id mapping since service expects pet_id
    application_data = {
        'user_id': data['user_id'],
        'pet_id': data['pet_id'],  # Keep as pet_id
        'applicant_name': data['applicant_name'],
        'applicant_email': data['applicant_email'],
        'applicant_phone': data.get('applicant_phone', ''),
        'applicant_address': data.get('applicant_address', ''),
        'status': 'pending'
    }

    result = AdoptionService.submit_application(application_data)

    if not result:
        return jsonify({"error": "Application could not be submitted"}), 400

    # Map response back to frontend field names
    return jsonify({
        "id": result['id'],  # Changed from result.id to result['id']
        "user_id": result['user_id'],
        "pet_id": result['pet_id'],
        "status": result['status'],
        "applicant_name": result['applicant_name'],
        "applicant_email": result['applicant_email']
    }), 201

@adoption_bp.route('/status/<int:user_id>', methods=['GET'])
def check_application_status(user_id):
    """
    Check the status of a user's adoption application
    ---
    tags:
      - Adoption
    parameters:
      - name: user_id
        in: path
        type: integer
        required: true
        description: The user ID associated with the application
    responses:
      200:
        description: Application status
        schema:
          type: object
          properties:
            status:
              type: string
              example: "pending"
      404:
        description: No application found
        schema:
          type: object
          properties:
            error:
              type: string
              example: "No application found for this user"
    """
    status = AdoptionService.get_application_status_by_user(user_id)
    if status is None:
        return {'error': 'No application found for this user'}, 404
    return {'user_id': user_id, 'status': status}, 200