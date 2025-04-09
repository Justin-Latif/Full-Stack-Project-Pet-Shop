from flask import Blueprint, request
from app.services.adoption import AdoptionService

adoption_bp = Blueprint('adoption', __name__)
