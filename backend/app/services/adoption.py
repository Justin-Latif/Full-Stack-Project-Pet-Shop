from app import db
from app.models.application import Application

class AdoptionService:
    """AdoptionService class"""

    # Simulated in-memory storage for applications
    next_id = 3
    applications = [
        {
            'id': 1,
            'user_id': 101,
            'pet_id': 201,
            'status': 'pending',
            'notes': 'Loves dogs, has fenced yard.'
        },
        {
            'id': 2,
            'user_id': 102,
            'pet_id': 202,
            'status': 'pending',
            'notes': 'First-time adopter, apartment living.'
        }
    ]

    @staticmethod
    def get_all_applications():
        return AdoptionService.applications

    @staticmethod
    def submit_application(data):
        # Simulate assigning a unique application ID
        application = {
            'id': AdoptionService.next_id,
            'user_id': data.get('user_id'),
            'pet_id': data.get('pet_id'),
            'notes': data.get('notes', ''),
            'status': 'pending'
        }
        AdoptionService.applications.append(application)
        AdoptionService.next_id += 1
        return application

    @staticmethod
    def get_application_status_by_user(user_id):
        # Find the latest application by this user
        for app in reversed(AdoptionService.applications):
            if app['user_id'] == user_id:
                return app['status']
        return None
