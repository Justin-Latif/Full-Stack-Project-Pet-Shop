from flask import Blueprint, request, jsonify
from app.services.pet import PetService
from app.db import get_db_connection  # Assuming this exists based on adoption.py

pet_bp = Blueprint('pet_bp', __name__)

@pet_bp.route('/search', methods=['GET'])
def search_pets():
    """
    Get all pets with optional sorting by type
    ---
    tags:
      - Pets
    parameters:
      - name: sort_by_type
        in: query
        type: boolean
        required: false
        description: Sort results by pet type
    responses:
      200:
        description: List of pets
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
                  type:
                    type: string
                    example: "dog"
                  breed:
                    type: string
                    example: "Beagle"
                  age:
                    type: integer
                    example: 4
    """
    pet_type = request.args.get('type', '').lower()

    query = "SELECT * FROM pets"
    params = []
    
    if pet_type:
        query += " WHERE LOWER(type) = ?"
        params.append(pet_type)
    
    conn = get_db_connection()
    pets = conn.execute(query, params).fetchall()
    conn.close()
    
    return jsonify({
        "results": [dict(pet) for pet in pets]
    }), 200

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
            - type
            - age
          properties:
            name:
              type: string
              example: "Luna"
            type:
              type: string
              example: "dog"
            breed:
              type: string
              example: "German Shepherd"
            age:
              type: integer
              example: 2
            description:
              type: string
              example: "Friendly and energetic"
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
                type:
                  type: string
                breed:
                  type: string
                age:
                  type: integer
    """
    data = request.get_json()
    required_fields = ['name', 'type', 'age']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO pets (name, type, breed, age, description)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        data['name'],
        data['type'],
        data.get('breed', ''),
        data['age'],
        data.get('description', '')
    ))
    pet_id = cursor.lastrowid
    conn.commit()
    
    new_pet = conn.execute('SELECT * FROM pets WHERE id = ?', (pet_id,)).fetchone()
    conn.close()
    
    return jsonify({
        "message": "Pet profile created",
        "pet": dict(new_pet)
    }), 201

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
    responses:
      200:
        description: Pet details
        schema:
          type: object
          properties:
            id:
              type: integer
            name:
              type: string
            type:
              type: string
            breed:
              type: string
            age:
              type: integer
            description:
              type: string
    """
    conn = get_db_connection()
    pet = conn.execute('SELECT * FROM pets WHERE id = ?', (pet_id,)).fetchone()
    conn.close()
    
    if not pet:
        return jsonify({"error": "Pet not found"}), 404
    
    return jsonify(dict(pet)), 200

@pet_bp.route('/<int:pet_id>', methods=['PUT'])
def update_pet(pet_id):
    """
    Update pet information
    ---
    tags:
      - Pets
    parameters:
      - name: pet_id
        in: path
        type: integer
        required: true
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            type:
              type: string
            breed:
              type: string
            age:
              type: integer
            description:
              type: string
    responses:
      200:
        description: Pet updated
        schema:
          type: object
          properties:
            message:
              type: string
            pet:
              type: object
    """
    data = request.get_json()
    updates = []
    params = []
    
    for field in ['name', 'type', 'breed', 'age', 'description']:
        if field in data:
            updates.append(f"{field} = ?")
            params.append(data[field])
    
    if not updates:
        return jsonify({"error": "No fields to update"}), 400
    
    params.append(pet_id)
    
    conn = get_db_connection()
    conn.execute(f'''
        UPDATE pets 
        SET {', '.join(updates)}
        WHERE id = ?
    ''', params)
    conn.commit()
    
    updated_pet = conn.execute('SELECT * FROM pets WHERE id = ?', (pet_id,)).fetchone()
    conn.close()
    
    return jsonify({
        "message": "Pet updated",
        "pet": dict(updated_pet)
    }), 200