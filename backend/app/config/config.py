import os

"""Config class"""
class Config:
    def __init__(self):
        pass
    
    SECRET_KEY = os.environ.get('SECRET_KEY')

    # Add database conection here:

    