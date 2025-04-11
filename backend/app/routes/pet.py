from flask import Blueprint, request, jsonify
from app.services.pet import PetService

pet_bp = Blueprint('pet_bp', __name__, url_prefix='/pets')


@pet_bp.route('/search', methods=['GET'])
def search_pets():
    breed = request.args.get('breed')
    location = request.args.get('location')
    pets = PetService.search_pets(breed, location)
    return jsonify({"results": pets}), 200


@pet_bp.route('/', methods=['POST'])
def add_pet():
    data = request.get_json()
    result = PetService.add_pet(data)
    return jsonify(result), 201


@pet_bp.route('/<int:pet_id>', methods=['PUT'])
def update_pet(pet_id):
    data = request.get_json()
    result = PetService.update_pet(pet_id, data)
    return jsonify(result), 200


@pet_bp.route('/<int:pet_id>', methods=['GET'])
def get_pet(pet_id):
    pet = PetService.get_pet_by_id(pet_id)
    return jsonify(pet), 200
