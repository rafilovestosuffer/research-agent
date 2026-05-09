# -*- coding: utf-8 -*-
"""
Finance Tracker Web - Flask Application
Bangladeshi Personal Finance Management System
"""

import os
import secrets
from datetime import datetime, timedelta

from flask import (
    Flask, request, jsonify, render_template,
    redirect, url_for, flash, session, g
)
from flask_login import LoginManager
from werkzeug.utils import secure_filename
from flask_cors import CORS

from models import db, User, Account, Category, Transaction, Budget, SavingsGoal, AuditLog
from extensions import limiter

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL") or "sqlite:///finance_tracker.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["WTF_CSRF_ENABLED"] = True
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"
login_manager.login_message = "Please log in to access this page."
login_manager.login_message_category = "info"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

limiter.init_app(app)
CORS(app)

@app.before_request
def before_request():
    g.current_time = datetime.utcnow()

@app.errorhandler(404)
def not_found(e):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Not found"}), 404
    return render_template("error.html", error="Page not found", code=404), 404

@app.errorhandler(500)
def server_error(e):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Server error"}), 500
    return render_template("error.html", error="Server error", code=500), 500

@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("[+] Database initialized successfully")

@app.cli.command("seed-data")
def seed_data():
    if User.query.filter_by(username="demo").first():
        print("[-] Demo user already exists")
        return

    demo = User(username="demo", email="demo@example.com", full_name="Demo User")
    demo.set_password("demo123")
    db.session.add(demo)
    db.session.commit()

    cash = Account(user_id=demo.id, name="Cash", account_type="cash", balance=5000, icon="fa-money-bill", color="#2ecc71")
    bank = Account(user_id=demo.id, name="Bank Account", account_type="bank", balance=50000, icon="fa-university", color="#3498db")
    db.session.add_all([cash, bank])

    salary = Category(user_id=demo.id, name="Salary", type="income", icon="fa-briefcase", color="#2ecc71")
    food = Category(user_id=demo.id, name="Food", type="expense", icon="fa-utensils", color="#e74c3c")
    transport = Category(user_id=demo.id, name="Transport", type="expense", icon="fa-car", color="#f39c12")
    db.session.add_all([salary, food, transport])
    db.session.commit()

    t1 = Transaction(user_id=demo.id, account_id=cash.id, category_id=salary.id, type="income", amount=50000, description="Monthly salary")
    t2 = Transaction(user_id=demo.id, account_id=cash.id, category_id=food.id, type="expense", amount=500, description="Grocery food")
    db.session.add_all([t1, t2])
    db.session.commit()

    print("[+] Demo data seeded successfully")
    print("    Login: demo / demo123")

@app.cli.command("create-backup")
def create_backup():
    import shutil
    backup_dir = "backups"
    os.makedirs(backup_dir, exist_ok=True)
    db_file = "finance_tracker.db"
    if os.path.exists(db_file):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        shutil.copy2(db_file, os.path.join(backup_dir, f"backup_{timestamp}.db"))
        print(f"[+] Backup created: backups/backup_{timestamp}.db")

from routes.auth import auth_bp
from routes.main import main_bp
from routes.api import api_bp
from routes.admin import admin_bp

app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)
app.register_blueprint(api_bp)
app.register_blueprint(admin_bp)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--prod":
        from waitress import serve
        print("Starting with Waitress production server...")
        serve(app, host="0.0.0.0", port=5000)
    else:
        debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() != "false"
        app.run(debug=debug_mode, host="0.0.0.0", port=5000)
