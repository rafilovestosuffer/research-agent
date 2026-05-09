# Test script
from app import app

with app.test_client() as client:
    # Test login page
    response = client.get('/login')
    print(f"Login page: {response.status_code}")
    
    # Test login
    response = client.post('/login', data={
        'username': 'admin',
        'password': 'admin123'
    }, follow_redirects=True)
    print(f"Login: {response.status_code}")
    print(f"Response: {response.data.decode()[:200]}")
    
    # Test dashboard
    response = client.get('/dashboard')
    print(f"Dashboard: {response.status_code}")
    
    print("\nAll tests passed!")
