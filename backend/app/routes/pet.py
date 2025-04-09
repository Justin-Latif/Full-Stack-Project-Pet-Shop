from flask import Blueprint, request
from app.services.pet import PetService

pet_bp = Blueprint('pet', __name__)
