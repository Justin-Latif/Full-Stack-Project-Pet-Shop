from app import db
from app.models.application import Application
from datetime import datetime

class AdoptionService:
    """AdoptionService class"""

    @staticmethod
    def get_all_applications():
        """Get all applications from the database"""
        applications = Application.query.all()
        return [{
            'id': app.id,
            'user_id': app.user_id,
            'pet_id': app.pet_id,
            'applicant_name': app.applicant_name,
            'applicant_email': app.applicant_email,
            'application_date': app.application_date.isoformat(),
            'status': app.status
        } for app in applications]

    @staticmethod
    def submit_application(data):
        """Submit a new application to the database"""
        try:
            application = Application(
                user_id=data.get('user_id'),
                pet_id=data.get('pet_id'),
                applicant_name=data.get('applicant_name'),
                applicant_email=data.get('applicant_email'),
                status='pending',
                application_date=datetime.utcnow()
            )
            
            db.session.add(application)
            db.session.commit()
            
            return {
                'id': application.id,
                'user_id': application.user_id,
                'pet_id': application.pet_id,
                'applicant_name': application.applicant_name,
                'applicant_email': application.applicant_email,
                'status': application.status,
                'application_date': application.application_date.isoformat()
            }
        except Exception as e:
            db.session.rollback()
            return None

    @staticmethod
    def get_application_status_by_user(user_id):
        """Get application status for a specific user"""
        application = Application.query.filter_by(user_id=user_id)\
                                     .order_by(Application.application_date.desc())\
                                     .first()
        return application.status if application else None