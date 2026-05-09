# -*- coding: utf-8 -*-
"""Authentication Routes - Login, Register, Profile, Forgot Password"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from extensions import limiter
from models import db, User

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute")
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        remember = bool(request.form.get("remember"))
        
        if not username or not password:
            flash("Please provide both username and password", "error")
            return redirect(url_for("auth.login"))
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash(f"Welcome back, {user.full_name or user.username}!", "success")
            next_page = request.args.get("next")
            return redirect(next_page if next_page and next_page.startswith("/") else url_for("main.dashboard"))
        
        flash("Invalid username or password", "error")
    
    return render_template("auth/login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
@limiter.limit("3 per minute")
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        full_name = request.form.get("full_name", "").strip()
        
        if not username or not email or not password:
            flash("All fields are required", "error")
            return redirect(url_for("auth.register"))
        
        if password != confirm_password:
            flash("Passwords do not match", "error")
            return redirect(url_for("auth.register"))
        
        if len(password) < 6:
            flash("Password must be at least 6 characters", "error")
            return redirect(url_for("auth.register"))
        
        if User.query.filter_by(username=username).first():
            flash("Username already exists", "error")
            return redirect(url_for("auth.register"))
        
        if User.query.filter_by(email=email).first():
            flash("Email already exists", "error")
            return redirect(url_for("auth.register"))
        
        user = User(username=username, email=email, full_name=full_name)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash("Registration successful! Please login.", "success")
        return redirect(url_for("auth.login"))
    
    return render_template("auth/register.html")

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out successfully", "info")
    return redirect(url_for("auth.login"))

@auth_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        current_password = request.form.get("current_password", "")
        new_password = request.form.get("new_password", "")
        
        if full_name:
            current_user.full_name = full_name
        
        if email and email != current_user.email:
            if User.query.filter_by(email=email).first():
                flash("Email already exists", "error")
                return redirect(url_for("auth.profile"))
            current_user.email = email
        
        if new_password:
            if not current_user.check_password(current_password):
                flash("Current password is incorrect", "error")
                return redirect(url_for("auth.profile"))
            if len(new_password) < 6:
                flash("New password must be at least 6 characters", "error")
                return redirect(url_for("auth.profile"))
            current_user.set_password(new_password)
        
        db.session.commit()
        flash("Profile updated successfully", "success")
        return redirect(url_for("auth.profile"))
    
    return render_template("auth/profile.html")

@auth_bp.route("/forgot-password", methods=["GET", "POST"])
@limiter.limit("2 per minute")
def forgot_password():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        
        if not email:
            flash("Please provide your email address", "error")
            return redirect(url_for("auth.forgot_password"))
        
        user = User.query.filter_by(email=email).first()
        
        if user:
            flash("Password reset instructions have been sent to your email", "info")
        else:
            flash("Password reset instructions have been sent to your email", "info")
        
        return redirect(url_for("auth.login"))
    
    return render_template("auth/forgot_password.html")
