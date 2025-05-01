# app/__init__.py

import os
import sqlite3
from flask import Flask
from flask_cors import CORS
from app.config import Config

from app.routes.auth import auth_bp
from app.routes.admin import admin_bp
from app.routes.adoption import adoption_bp
from app.routes.user import user_bp
from app.routes.pet import pet_bp
from app.routes.oauth import oauth_bp
from app.sample_data import create_sample_data

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'database.db')

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = "abc123"
    app.config['GITHUB_CLIENT_ID'] = "0be2ed9d19fb7fa446c3"
    app.config['GITHUB_CLIENT_SECRET'] = "4310fcac2370bd2b56585689b1cd3393ed82d3dd"
    app.config.from_object(Config)


    CORS(app, resources={r"/api/*": {"origins": "http://localhost:5173"}})

    # Create all tables if they don't exist
    with app.app_context():
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT,
                first_name TEXT,
                last_name TEXT,
                phone TEXT,
                address TEXT
            )
        ''')

        # Create pets table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS pets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                type TEXT NOT NULL,
                age INTEGER,
                breed TEXT,
                description TEXT,
                is_adopted BOOLEAN DEFAULT 0,
                adoption_date TEXT,
                owner_id INTEGER,
                FOREIGN KEY (owner_id) REFERENCES users (id)
            )
        ''')

        # Create applications table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                pet_id INTEGER,
                applicant_name TEXT,
                applicant_email TEXT,
                status TEXT,
                application_date TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id),
                FOREIGN KEY (pet_id) REFERENCES pets (id)
            )
        ''')

        # Seed sample data if users table is empty
        cursor.execute('SELECT COUNT(*) FROM users')
        if cursor.fetchone()[0] == 0:
            create_sample_data(conn)

        conn.commit()
        conn.close()

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(adoption_bp, url_prefix='/api/adoption')
    app.register_blueprint(user_bp, url_prefix='/api/user')
    app.register_blueprint(pet_bp, url_prefix='/api/pet')
    app.register_blueprint(oauth_bp, url_prefix='/api/oauth')

    return app
