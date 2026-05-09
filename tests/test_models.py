"""
Unit tests for database models.
"""
import pytest
from models import User, Account, Transaction, Category


class TestUserModel:
    """Tests for the User model."""
    
    def test_create_user(self, app):
        """Test creating a new user."""
        with app.app_context():
            user = User(username='john', email='john@example.com')
            user.set_password('secret123')
            db.session.add(user)
            db.session.commit()
            
            assert user.id is not None
            assert user.username == 'john'
            assert user.email == 'john@example.com'
            assert user.check_password('secret123')
            assert not user.check_password('wrongpassword')
    
    def test_user_password_hashing(self, app):
        """Test that passwords are properly hashed."""
        with app.app_context():
            user = User(username='jane', email='jane@example.com')
            user.set_password('mypassword')
            db.session.add(user)
            db.session.commit()
            
            assert user.password_hash != 'mypassword'
            assert len(user.password_hash) > 20


class TestAccountModel:
    """Tests for the Account model."""
    
    def test_create_account(self, app):
        """Test creating a new account."""
        with app.app_context():
            user = User(username='test', email='test@example.com')
            user.set_password('pass')
            db.session.add(user)
            db.session.commit()
            
            account = Account(
                name='Savings',
                account_type='savings',
                balance=5000.00,
                user_id=user.id
            )
            db.session.add(account)
            db.session.commit()
            
            assert account.id is not None
            assert account.name == 'Savings'
            assert account.balance == 5000.00
            assert account.user_id == user.id


class TestCategoryModel:
    """Tests for the Category model."""
    
    def test_create_category(self, app):
        """Test creating a category."""
        with app.app_context():
            category = Category(
                name='Groceries',
                category_type='expense',
                icon='🛒'
            )
            db.session.add(category)
            db.session.commit()
            
            assert category.id is not None
            assert category.name == 'Groceries'
            assert category.category_type == 'expense'


# Import db for use in tests
from extensions import db
