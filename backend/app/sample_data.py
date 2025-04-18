from werkzeug.security import generate_password_hash
from datetime import datetime

def create_sample_data(app):
    with app.app_context():
        # Import models inside the function to avoid circular imports
        from app.models.user import User
        from app.models.application import Application
        from app.models.pet import Pet  # Assuming you have a Pet model
        from app import db

        # Clear existing data and create tables
        db.drop_all()
        db.create_all()

        # Sample Users
        users = [
            {
                'username': 'admin',
                'email': 'admin@petadopt.com',
                'password': 'Admin@123',
                'first_name': 'Admin',
                'last_name': 'User',
                'phone': '555-0101',
                'address': '123 Admin St, Pet City',
                'role': 'admin'
            },
            {
                'username': 'john_doe',
                'email': 'john@example.com',
                'password': 'John@123',
                'first_name': 'John',
                'last_name': 'Doe',
                'phone': '555-0202',
                'address': '456 Main St, Pet Town',
                'role': 'user'
            },
            {
                'username': 'jane_smith',
                'email': 'jane@example.com',
                'password': 'Jane@123',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'phone': '555-0303',
                'address': '789 Oak Ave, Pet Village',
                'role': 'user'
            }
        ]

        # Add users to database and collect their IDs
        user_objects = []
        for user_data in users:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                phone=user_data['phone'],
                address=user_data['address'],
                role=user_data.get('role', 'user')
            )
            user.password_hash = generate_password_hash(user_data['password'])
            db.session.add(user)
            user_objects.append(user)
        
        db.session.flush()  # Get the user IDs before commit

        # Sample Pets (if you don't have pets, we'll use placeholder IDs)
        pets = [
            {'id': 1, 'name': 'Buddy', 'type': 'Dog'},
            {'id': 2, 'name': 'Whiskers', 'type': 'Cat'}
        ]

        # Sample Applications
        applications = [
            {
                'user_id': user_objects[1].id,  # john_doe
                'pet_id': 1,
                'applicant_name': 'John Doe',
                'applicant_email': 'john@example.com',
                'status': 'pending',
                'notes': 'Loves dogs, has fenced yard.',
                'application_date': datetime.datetime()
            },
            {
                'user_id': user_objects[2].id,  # jane_smith
                'pet_id': 2,
                'applicant_name': 'Jane Smith',
                'applicant_email': 'jane@example.com',
                'status': 'pending',
                'notes': 'First-time adopter, apartment living.',
                'application_date': datetime.datetime()
            }
        ]

        # Add applications to database
        for app_data in applications:
            application = Application(
                user_id=app_data['user_id'],
                pet_id=app_data['pet_id'],
                applicant_name=app_data['applicant_name'],
                applicant_email=app_data['applicant_email'],
                status=app_data['status'],
                notes=app_data['notes'],
                application_date=app_data['application_date']
            )
            db.session.add(application)

        db.session.commit()