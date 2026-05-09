"""
Staging environment configuration for Finance Tracker.
"""
import os
from datetime import timedelta


class StagingConfig:
    """Staging/QA environment configuration."""
    
    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY', 'staging-secret-key-change-me')
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = timedelta(hours=12)
    
    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get('STAGING_DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # CSRF Protection
    WTF_CSRF_ENABLED = True
    
    # Email (Staging - uses test mail service)
    MAIL_USE_TLS = True
    MAIL_PORT = 587
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'smtp.mailtrap.io')
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # Logging
    LOG_LEVEL = 'DEBUG'
    LOG_FILE = '/var/log/finance-tracker/staging.log'
    
    # Testing
    TESTING = False
    WTF_CSRF_ENABLED = True