"""
Middleware for request/response processing.
"""
from flask import request, g
from datetime import datetime
import time


def request_logger(app):
    """Log all incoming requests."""
    
    @app.before_request
    def before_request():
        g.start_time = time.time()
        g.request_id = f"{datetime.now().timestamp()}-{request.remote_addr}"
        
        app.logger.info(
            f"Request started: {request.method} {request.path} "
            f"from {request.remote_addr}"
        )
    
    @app.after_request
    def after_request(response):
        if hasattr(g, 'start_time'):
            duration = time.time() - g.start_time
            app.logger.info(
                f"Request completed: {request.method} {request.path} "
                f"status={response.status_code} duration={duration:.3f}s"
            )
        return response


def add_security_headers(app):
    """Add security headers to all responses."""
    
    @app.after_request
    def security_headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        return response


def cors_handler(app):
    """Handle CORS for API endpoints."""
    
    @app.after_request
    def add_cors_headers(response):
        if request.path.startswith('/api/'):
            response.headers['Access-Control-Allow-Origin'] = '*'
            response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, PATCH, DELETE, OPTIONS'
            response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
        return response