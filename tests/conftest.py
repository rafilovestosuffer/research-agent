"""
Pytest configuration and fixtures for testing the Finance Tracker application.
"""
import pytest
from app import create_app
from extensions import db
from models import User, Account


@pytest.fixture
def app():
    """Create and configure a test application instance."""
    app = create_app()
    app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'WTF_CSRF_ENABLED': False,
        'SECRET_KEY': 'test-secret-key'
    })
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create a test client."""
    return app.test_client()


@pytest.fixture
def authenticated_client(app, client):
    """Create an authenticated test client."""
    with app.app_context():
        user = User(
            username='testuser',
            email='test@example.com'
        )
        user.set_password('testpassword123')
        db.session.add(user)
        db.session.commit()
        
        client.post('/auth/login', data={
            'email': 'test@example.com',
            'password': 'testpassword123'
        }, follow_redirects=True)
        
    return client


@pytest.fixture
def sample_account(app, authenticated_client):
    """Create a sample account for testing."""
    with app.app_context():
        user = User.query.filter_by(email='test@example.com').first()
        account = Account(
            name='Test Checking',
            account_type='checking',
            balance=1000.00,
            user_id=user.id
        )
        db.session.add(account)
        db.session.commit()
        return account.id
