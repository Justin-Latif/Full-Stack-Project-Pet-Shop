import json

def test_login_success(client):
    """Test successful login"""
    response = client.post(
        '/api/auth/login',
        data=json.dumps({
            'username': 'admin',
            'password': 'admin123'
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
        data=json.dumps({}),
        content_type='application/json'
    )
    assert response.status_code == 400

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
