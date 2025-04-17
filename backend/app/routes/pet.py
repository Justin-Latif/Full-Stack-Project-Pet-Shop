from flask import Blueprint, request, jsonify
from app.services.pet import PetService

pet_bp = Blueprint('pet_bp', __name__)


@pet_bp.route('/search', methods=['GET'])
def search_pets():
    """
    Search for pets by breed and/or location
    ---
    tags:
      - Pets
    parameters:
      - name: breed
        in: query
        type: string
        required: false
        description: Filter by breed (e.g., "Labrador")
      - name: location
        in: query
        type: string
        required: false
        description: Filter by location (e.g., "Boston")
    responses:
      200:
        description: A list of pets matching the search criteria
        schema:
          type: object
          properties:
            results:
              type: array
              items:
                type: object
                properties:
                  id:
                    type: integer
                    example: 1
                  name:
                    type: string
                    example: "Max"
                  breed:
                    type: string
                    example: "Beagle"
                  age:
                    type: integer
                    example: 4
                  location:
                    type: string
                    example: "New Haven"
    """
    breed = request.args.get('breed')
    location = request.args.get('location')
    pets = PetService.search_pets(breed, location)
    return jsonify({"results": pets}), 200


@pet_bp.route('/', methods=['POST'])
def add_pet():
    """
    Add a new pet to the adoption database
    ---
    tags:
      - Pets
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - name
            - breed
            - age
            - location
          properties:
            name:
              type: string
              example: "Luna"
            breed:
              type: string
              example: "German Shepherd"
            age:
              type: integer
              example: 2
            location:
              type: string
              example: "Hartford"
    responses:
      201:
        description: Pet added successfully
        schema:
        type: object
        properties:
            message:
            type: string
            example: "Pet profile created"
            pet:
            type: object
            properties:
              name:
                type: string
                example: "Luna"
              breed:
                type: string
                example: "German Shepherd"
              age:
                type: integer
                example: 2
              location:
                type: string
                example: "Hartford"
    """
    data = request.get_json()
    result = PetService.add_pet(data)
    return jsonify(result), 201


@pet_bp.route('/<int:pet_id>', methods=['PUT'])
def update_pet(pet_id):
    """
    Update information for an existing pet
    ---
    tags:
      - Pets
    parameters:
      - name: pet_id
        in: path
        type: integer
        required: true
        description: ID of the pet to update
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
              example: "Rocky"
            breed:
              type: string
              example: "Bulldog"
            age:
              type: integer
              example: 5
            location:
              type: string
              example: "Stamford"
    responses:
      200:
        description: Pet information updated successfully
        schema:
          type: object
          properties:
            message:
              type: string
              example: "Pet updated"
            updated_data:
              type: object
    """
    data = request.get_json()
    result = PetService.update_pet(pet_id, data)
    return jsonify(result), 200


@pet_bp.route('/<int:pet_id>', methods=['GET'])
def get_pet(pet_id):
    """
    Get details of a specific pet
    ---
    tags:
      - Pets
    parameters:
      - name: pet_id
        in: path
        type: integer
        required: true
        description: ID of the pet to retrieve
    responses:
      200:
        description: Pet details retrieved successfully
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 3
            name:
              type: string
              example: "Charlie"
            breed:
              type: string
              example: "Golden Retriever"
            age:
              type: integer
              example: 1
            location:
              type: string
              example: "Norwalk"
    """
    pet = PetService.get_pet_by_id(pet_id)
    return jsonify(pet), 200
