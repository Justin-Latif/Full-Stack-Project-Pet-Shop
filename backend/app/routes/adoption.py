from flask import Blueprint, request, jsonify
from app.services.adoption import AdoptionService

adoption_bp = Blueprint('adoption', __name__)

# View all submitted applications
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

# Submit an application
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
            - animal_id
          properties:
            user_id:
              type: integer
              example: 3
            animal_id:
              type: integer
              example: 10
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
            notes:
              type: string
              example: "First-time adopter"
      400:
        description: Submission failed due to invalid input or backend error
        schema:
          type: object
          properties:
            error:
              type: string
              example: "Application could not be submitted"
    """
    data = request.get_json()
    result = AdoptionService.submit_application(data)

    if not result:
        return jsonify({"error": "Application could not be submitted"})

    return jsonify(result), 201

# Check Application Status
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
        description: No application found for the given user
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
