"""
Admin Routes
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from functools import wraps
from datetime import datetime, timedelta

from extensions import db
from models import User, Account, Transaction, Category, Budget, SavingsGoal, AuditLog

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('এই পেজে প্রবেশ করার অনুমতি নেই', 'error')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    stats = {
        'total_users': User.query.count(),
        'total_transactions': Transaction.query.count(),
        'total_accounts': Account.query.count(),
    }
    recent_logs = AuditLog.query.order_by(AuditLog.created_at.desc()).limit(10).all()
    return render_template('admin/dashboard.html', stats=stats, logs=recent_logs)

@admin_bp.route('/users')
@login_required
@admin_required
def users():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    users = User.query.order_by(User.created_at.desc()).paginate(page=page, per_page=per_page)
    return render_template('admin/users.html', users=users)

@admin_bp.route('/users/<int:user_id>/toggle-admin', methods=['POST'])
@login_required
@admin_required
def toggle_admin(user_id):
    user = User.query.get_or_404(user_id)
    user.is_admin = not user.is_admin
    db.session.commit()
    flash(f'{user.username} এডমিন স্ট্যাটাস আপডেট হয়েছে', 'success')
    return redirect(url_for('admin.users'))

@admin_bp.route('/users/<int:user_id>/toggle-active', methods=['POST'])
@login_required
@admin_required
def toggle_active(user_id):
    user = User.query.get_or_404(user_id)
    user.is_active = not user.is_active
    db.session.commit()
    flash(f'{user.username} অ্যাকাউন্ট স্ট্যাটাস আপডেট হয়েছে', 'success')
    return redirect(url_for('admin.users'))

@admin_bp.route('/audit-logs')
@login_required
@admin_required
def audit_logs():
    page = request.args.get('page', 1, type=int)
    per_page = 50
    logs = AuditLog.query.order_by(AuditLog.created_at.desc()).paginate(page=page, per_page=per_page)
    return render_template('admin/audit_logs.html', logs=logs)

@admin_bp.route('/database')
@login_required
@admin_required
def database():
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    tables = inspector.get_table_names()
    table_info = {}
    for table in tables:
        table_info[table] = db.session.execute(db.text(f"SELECT COUNT(*) FROM {table}")).scalar()
    return render_template('admin/database.html', tables=tables, table_info=table_info)

@admin_bp.route('/stats/api')
@login_required
@admin_required
def stats_api():
    stats = {
        'users': User.query.count(),
        'accounts': Account.query.count(),
        'transactions': Transaction.query.count(),
        'categories': Category.query.count(),
        'budgets': Budget.query.count(),
        'goals': SavingsGoal.query.count(),
    }
    return jsonify(stats)
