from flask import Blueprint, request, jsonify
from app.db import get_db_connection

pet_bp = Blueprint('pet_bp', __name__)

@pet_bp.route('/search', methods=['GET'])
def search_pets():
    """
    Search pets with optional type filtering
    ---
    tags:
      - Pets
    parameters:
      - name: type
        in: query
        type: string
        required: false
        description: Filter pets by type (e.g., dog, cat, other)
        example: dog
    responses:
      200:
        description: List of pets matching criteria
        schema:
          type: object
          properties:
            results:
              type: array
              items:
                $ref: '#/definitions/Pet'
      500:
        description: Server error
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
    
    return jsonify({"results": [dict(pet) for pet in pets]}), 200

@pet_bp.route('/', methods=['POST'])
def add_pet():
    """
    Create a new pet profile
    ---
    tags:
      - Pets
    parameters:
      - in: body
        name: pet
        required: true
        schema:
          $ref: '#/definitions/PetInput'
    responses:
      201:
        description: Pet created successfully
        schema:
          $ref: '#/definitions/Pet'
      400:
        description: Missing required fields
      500:
        description: Database error
    """
    data = request.get_json()
    required_fields = ['name', 'type', 'age']
    
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO pets (
                name, type, breed, age, description, image_url
            ) VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            data['name'],
            data['type'],
            data.get('breed', ''),
            data['age'],
            data.get('description', ''),
            data.get('image_url', '')
        ))
        pet_id = cursor.lastrowid
        conn.commit()
        
        new_pet = conn.execute('SELECT * FROM pets WHERE id = ?', (pet_id,)).fetchone()
        return jsonify({"message": "Pet created", "pet": dict(new_pet)}), 201
        
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@pet_bp.route('/<int:pet_id>', methods=['PUT'])
def update_pet(pet_id):
    """
    Update an existing pet's information
    ---
    tags:
      - Pets
    parameters:
      - name: pet_id
        in: path
        type: integer
        required: true
        description: ID of pet to update
      - in: body
        name: updates
        required: true
        schema:
          $ref: '#/definitions/PetUpdate'
    responses:
      200:
        description: Pet updated successfully
        schema:
          $ref: '#/definitions/Pet'
      400:
        description: No valid fields to update
      404:
        description: Pet not found
      500:
        description: Database error
    """
    data = request.get_json()
    updates = []
    params = []
    
    updatable_fields = ['name', 'type', 'breed', 'age', 'description', 'image_url']
    
    for field in updatable_fields:
        if field in data:
            updates.append(f"{field} = ?")
            params.append(data[field])
    
    if not updates:
        return jsonify({"error": "No valid fields to update"}), 400
    
    params.append(pet_id)
    
    conn = get_db_connection()
    try:
        conn.execute(f'UPDATE pets SET {", ".join(updates)} WHERE id = ?', params)
        conn.commit()
        
        updated_pet = conn.execute('SELECT * FROM pets WHERE id = ?', (pet_id,)).fetchone()
        if not updated_pet:
            return jsonify({"error": "Pet not found"}), 404
            
        return jsonify({"message": "Pet updated", "pet": dict(updated_pet)}), 200
        
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@pet_bp.route('/<int:pet_id>', methods=['GET'])
def get_pet(pet_id):
    """
    Get detailed information about a specific pet
    ---
    tags:
      - Pets
    parameters:
      - name: pet_id
        in: path
        type: integer
        required: true
        description: ID of pet to retrieve
    responses:
      200:
        description: Pet details
        schema:
          $ref: '#/definitions/Pet'
      404:
        description: Pet not found
    """
    conn = get_db_connection()
    pet = conn.execute('SELECT * FROM pets WHERE id = ?', (pet_id,)).fetchone()
    conn.close()
    
    if not pet:
        return jsonify({"error": "Pet not found"}), 404
    
    return jsonify(dict(pet)), 200
