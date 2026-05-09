"""
Health check routes for monitoring and diagnostics.
"""
from flask import Blueprint, jsonify, current_app
from extensions import db
import os
import sys

health_bp = Blueprint('health', __name__)


@health_bp.route('/health')
def health_check():
    """Basic health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'finance-tracker',
        'version': '1.0.0'
    })


@health_bp.route('/health/ready')
def readiness_check():
    """Check if the application is ready to serve traffic."""
    checks = {
        'database': check_database(),
        'application': check_application()
    }
    
    all_healthy = all(checks.values())
    status_code = 200 if all_healthy else 503
    
    return jsonify({
        'status': 'ready' if all_healthy else 'not_ready',
        'checks': checks
    }), status_code


@health_bp.route('/health/live')
def liveness_check():
    """Check if the application is alive."""
    return jsonify({
        'status': 'alive',
        'pid': os.getpid()
    })


def check_database():
    """Verify database connectivity."""
    try:
        db.session.execute(db.text('SELECT 1'))
        return True
    except Exception:
        return False


def check_application():
    """Verify application can handle requests."""
    try:
        return current_app is not None
    except Exception:
        return False