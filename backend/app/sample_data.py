# app/sample_data.py

from datetime import datetime
from werkzeug.security import generate_password_hash

def create_sample_data(conn):
    """Creates sample data"""
    cursor = conn.cursor()

    # --- Users ---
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
        }
    ]

    user_ids = []
    for user in users:
        hashed_pw = generate_password_hash(user['password'])
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, first_name, last_name, phone, address)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            user['username'],
            user['email'],
            hashed_pw,
            user['first_name'],
            user['last_name'],
            user['phone'],
            user['address']
        ))
        user_ids.append(cursor.lastrowid)

    # --- Pets ---
    pets = [
        {'name': 'Buddy', 'type':
         'Dog', 
         'age': 3, 
         'breed': 'Labrador', 
         'description': 'Friendly dog',
         'image_url': 'https://images.dog.ceo/breeds/terrier-scottish/n02097298_12063.jpg'},
        {'name': 'Whiskers',
         'type': 'Cat', 
         'age': 2, 
         'breed': 'Siamese', 
         'description': 'Quiet cat',
         'image_url': 
         'https://www.argospetinsurance.co.uk/assets/uploads/2017/12/cat-pet-animal-domestic-104827.jpeg'}
    ]

    pet_ids = []
    for pet in pets:
        cursor.execute('''
            INSERT INTO pets (name, type, age, breed, description, image_url)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            pet['name'],
            pet['type'],
            pet['age'],
            pet['breed'],
            pet['description'],
            pet['image_url']
        ))
        pet_ids.append(cursor.lastrowid)

    # --- Applications ---
    applications = [
        {
            'user_id': user_ids[1],  # john_doe
            'pet_id': pet_ids[0],    # Buddy
            'applicant_name': 'John Doe',
            'applicant_email': 'john@example.com',
            'status': 'pending',
            'application_date': datetime.now().isoformat()
        },
        {
            'user_id': user_ids[2],  # jane_smith
            'pet_id': pet_ids[1],    # Whiskers
            'applicant_name': 'Jane Smith',
            'applicant_email': 'jane@example.com',
            'status': 'pending',
            'application_date': datetime.now().isoformat()
        }
    ]

    for app in applications:
        cursor.execute('''
            INSERT INTO applications (user_id, pet_id, applicant_name, applicant_email, status, application_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            app['user_id'],
            app['pet_id'],
            app['applicant_name'],
            app['applicant_email'],
            app['status'],
            app['application_date']
        ))

    conn.commit()
