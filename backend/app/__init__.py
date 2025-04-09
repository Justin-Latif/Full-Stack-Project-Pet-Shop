from flask import Flask
from app.extensions import db

def create_app():
    app = Flask(__name__)
    
    # add sqlite connection here for milestone 6:

    return app