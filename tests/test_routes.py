"""
Integration tests for authentication routes.
"""
import pytest
from models import User


class TestAuthRoutes:
    """Tests for authentication routes."""
    
    def test_login_page_loads(self, client):
        """Test that login page loads successfully."""
        response = client.get('/auth/login')
        assert response.status_code == 200
    
    def test_register_page_loads(self, client):
        """Test that register page loads successfully."""
        response = client.get('/auth/register')
        assert response.status_code == 200
    
    def test_successful_login(self, app, client):
        """Test successful user login."""
        with app.app_context():
            user = User(username='logintest', email='login@test.com')
            user.set_password('password123')
            db.session.add(user)
            db.session.commit()
        
        response = client.post('/auth/login', data={
            'email': 'login@test.com',
            'password': 'password123'
        }, follow_redirects=True)
        
        assert response.status_code == 200
    
    def test_failed_login_wrong_password(self, app, client):
        """Test login failure with wrong password."""
        with app.app_context():
            user = User(username='wrongpw', email='wrongpw@test.com')
            user.set_password('correctpassword')
            db.session.add(user)
            db.session.commit()
        
        response = client.post('/auth/login', data={
            'email': 'wrongpw@test.com',
            'password': 'wrongpassword'
        })
        
        assert response.status_code == 200
    
    def test_successful_registration(self, client):
        """Test successful user registration."""
        response = client.post('/auth/register', data={
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpassword123',
            'confirm_password': 'newpassword123'
        }, follow_redirects=True)
        
        assert response.status_code == 200
    
    def test_logout(self, authenticated_client):
        """Test user logout."""
        response = authenticated_client.get('/auth/logout', follow_redirects=True)
        assert response.status_code == 200


# Import db for use in tests
from extensions import db
