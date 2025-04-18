import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import Config


db = SQLAlchemy()

# from app.extensions import db
from app.routes.auth import auth_bp
from app.routes.admin import admin_bp
from app.routes.adoption import adoption_bp
from app.routes.user import user_bp
from app.routes.pet import pet_bp
from app.models.user import User
from app.sample_data import create_sample_data

def create_app():
    app = Flask(__name__)

    # load_dotenv()
    # app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    # add sqlite connection here for milestone 6:
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()
        from app.models.user import User
        if User.query.count() == 0:  # Only populate if no users exist
            from sample_data import create_sample_data
            create_sample_data(app)

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(adoption_bp, url_prefix='/api/adoption')
    app.register_blueprint(user_bp, url_prefix='/api/user')
    app.register_blueprint(pet_bp, url_prefix='/api/pet')

    if User.count == 0:  # Only populate if no users exist
        create_sample_data(app)


    return app
