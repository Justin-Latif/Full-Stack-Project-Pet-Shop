import json

def test_login_success(client):
    """Test successful login"""
    response = client.post(
        '/api/auth/login',
        data=json.dumps({
            'username': 'admin',
            'password': 'Admin@123'  # Correct password from sample data
        }),
        content_type='application/json'
    )
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'token' in data
    assert data['token'].startswith('mock-token-')


def test_login_missing_credentials(client):
    """Test login with missing credentials"""
    response = client.post(
        '/api/auth/login',
        data=json.dumps({}),  # Empty payload
        content_type='application/json'
    )
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'error' in data
    assert data['error'] == 'Username and password are required'


def test_login_invalid_credentials(client):
    """Test login with invalid credentials"""
    response = client.post(
        '/api/auth/login',
        data=json.dumps({
            'username': 'admin',
            'password': 'wrongpassword'
        }),
        content_type='application/json'
    )
    assert response.status_code == 401
    data = json.loads(response.data)
    assert 'error' in data
    assert data['error'] == 'Invalid username or password'
