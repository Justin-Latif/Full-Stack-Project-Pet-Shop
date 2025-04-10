from flask import Blueprint, request
from app.services.auth import AuthService

auth_bp = Blueprint('auth', __name__)
