from app import db
from app.services.user import User
from werkzeug.security import generate_password_hash

def create_sample_data(app):
    with app.app_context():
        # Clear existing data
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
                'address': '123 Admin St, Pet City'
            },
            {
                'username': 'john_doe',
                'email': 'john@example.com',
                'password': 'John@123',
                'first_name': 'John',
                'last_name': 'Doe',
                'phone': '555-0202',
                'address': '456 Main St, Pet Town'
            },
            {
                'username': 'jane_smith',
                'email': 'jane@example.com',
                'password': 'Jane@123',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'phone': '555-0303',
                'address': '789 Oak Ave, Pet Village'
            },
            {
                'username': 'mike_jones',
                'email': 'mike@example.com',
                'password': 'Mike@123',
                'first_name': 'Mike',
                'last_name': 'Jones',
                'phone': '555-0404',
                'address': '321 Pine Rd, Pet County'
            },
            {
                'username': 'sarah_lee',
                'email': 'sarah@example.com',
                'password': 'Sarah@123',
                'first_name': 'Sarah',
                'last_name': 'Lee',
                'phone': '555-0505',
                'address': '654 Elm Blvd, Pet State'
            }
        ]

        # Add users to database
        for user_data in users:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                phone=user_data['phone'],
                address=user_data['address']
            )
            user.password_hash = generate_password_hash(user_data['password'])
            db.session.add(user)

        db.session.commit()
        print("Sample data created successfully!")

if __name__ == '__main__':
    create_sample_data()