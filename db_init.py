"""
Database initialization and seed data management.
"""
from extensions import db
from models import User, Account, Category, Transaction
from datetime import datetime, timedelta
import random


def init_database(app):
    """Initialize database tables."""
    with app.app_context():
        db.create_all()
        print("Database tables created successfully.")


def seed_categories():
    """Seed default categories if they don't exist."""
    from constants import DEFAULT_EXPENSE_CATEGORIES, DEFAULT_INCOME_CATEGORIES
    
    # Expense categories
    for cat_id, name, icon in DEFAULT_EXPENSE_CATEGORIES:
        if not Category.query.filter_by(name=name).first():
            category = Category(
                name=name,
                category_type='expense',
                icon=icon
            )
            db.session.add(category)
    
    # Income categories
    for cat_id, name, icon in DEFAULT_INCOME_CATEGORIES:
        if not Category.query.filter_by(name=name).first():
            category = Category(
                name=name,
                category_type='income',
                icon=icon
            )
            db.session.add(category)
    
    db.session.commit()
    print("Categories seeded successfully.")


def create_demo_user(app):
    """Create a demo user for testing."""
    with app.app_context():
        if User.query.filter_by(email='demo@finance-tracker.com').first():
            print("Demo user already exists.")
            return
        
        user = User(
            username='demo',
            email='demo@finance-tracker.com',
            is_admin=False
        )
        user.set_password('demo123')
        db.session.add(user)
        db.session.commit()
        
        # Create demo accounts
        accounts = [
            Account(name='Checking Account', account_type='checking', balance=5000.00, user_id=user.id),
            Account(name='Savings Account', account_type='savings', balance=15000.00, user_id=user.id),
            Account(name='Credit Card', account_type='credit', balance=-500.00, user_id=user.id)
        ]
        
        for account in accounts:
            db.session.add(account)
        
        db.session.commit()
        print("Demo user created: demo@finance-tracker.com / demo123")


def reset_database(app):
    """Drop and recreate all database tables."""
    with app.app_context():
        db.drop_all()
        db.create_all()
        seed_categories()
        create_demo_user(app)
        print("Database reset complete.")