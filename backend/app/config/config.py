import os

class Config:
    """Config class"""
    
    def __init__(self):
        pass

    SECRET_KEY = os.environ.get('SECRET_KEY')

    # Add database conection here:

    