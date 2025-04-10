from flask import Blueprint, request
from app.services.user import UserService

user_bp = Blueprint('user', __name__)
