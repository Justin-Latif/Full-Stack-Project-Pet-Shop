from app.services.adoption import AdoptionService

class AdminService():
    """AdminService class"""

    def __init__(self):
        pass

    @staticmethod
    def update_application_status(app_id, new_status):
        for app in AdoptionService.applications:
            if app['id'] == app_id:
                if new_status.lower() in ['approved', 'rejected']:
                    app['status'] = new_status.lower()
                    return app
                else:
                    return {'error': 'Invalid status value. Use "approved" or "rejected".'}
        return {'error': 'Application not found'}
