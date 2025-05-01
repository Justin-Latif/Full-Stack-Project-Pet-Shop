import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """Config class"""
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(basedir, 'data', 'database.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    OAUTH2_PROVIDERS = {

        'google': {
            'client_id':     os.environ.get('GOOGLE_CLIENT_ID'),
            'client_secret': os.environ.get('GOOGLE_CLIENT_SECRET'),
            'authorize_url': 'https://accounts.google.com/o/oauth2/auth',
            'token_url':     'https://oauth2.googleapis.com/token',
            'userinfo': {
                'url':   'https://www.googleapis.com/oauth2/v3/userinfo',
                'email': lambda js: js['email'],
            },
            'scopes': ['openid', 'email', 'profile'],
        },
        
        'github': {
            'client_id': '0be2ed9d19fb7fa446c3',
            'client_secret': '4310fcac2370bd2b56585689b1cd3393ed82d3dd',
            'authorize_url': 'https://github.com/login/oauth/authorize',
            'token_url':     'https://github.com/login/oauth/access_token',
            'userinfo': {
                'url':   'https://api.github.com/user/emails',
                'email': lambda js: js[0]['email'],
            },
            'scopes': ['user:email'],
        },
    }