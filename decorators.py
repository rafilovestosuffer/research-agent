"""
Custom decorators for Finance Tracker application.
"""
from functools import wraps
from flask import flash, redirect, url_for, abort
from flask_login import current_user
import time


def admin_required(f):
    """Decorator to require admin privileges."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login'))
        if not getattr(current_user, 'is_admin', False):
            abort(403)
        return f(*args, **kwargs)
    return decorated_function


def rate_limit(max_calls=10, period=60):
    """Decorator to rate limit a function."""
    def decorator(f):
        calls = []
        
        @wraps(f)
        def wrapper(*args, **kwargs):
            now = time.time()
            calls[:] = [t for t in calls if t > now - period]
            
            if len(calls) >= max_calls:
                abort(429)
            
            calls.append(now)
            return f(*args, **kwargs)
        return wrapper
    return decorator


def handle_exceptions(f):
    """Decorator to handle exceptions in routes."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            from flask import current_app
            current_app.logger.error(f"Error in {f.__name__}: {str(e)}")
            flash('An error occurred. Please try again.', 'danger')
            return redirect(url_for('main.dashboard'))
    return wrapper