from flask import Blueprint, request
from app.services.admin import AdminService

admin_bp = Blueprint('admin', __name__)
