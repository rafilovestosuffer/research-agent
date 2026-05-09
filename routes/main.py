# -*- coding: utf-8 -*-
"""Main Routes - Dashboard, Accounts, Transactions, Budgets"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from datetime import datetime, timedelta
from extensions import db
from models import Account, Transaction, Budget, SavingsGoal, Category, User, AuditLog

main_bp = Blueprint('main', __name__)

# ============================================================
# Dashboard
# ============================================================

@main_bp.route('/')
@main_bp.route('/dashboard')
@login_required
def dashboard():
    # Get accounts
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    total_balance = sum(a.balance for a in accounts)
    
    # Get recent transactions
    recent_transactions = Transaction.query.filter_by(user_id=current_user.id)\
        .order_by(Transaction.date.desc()).limit(10).all()
    
    # Get budgets
    budgets = Budget.query.filter_by(user_id=current_user.id).all()
    
    # Get savings goals
    goals = SavingsGoal.query.filter_by(user_id=current_user.id).all()
    
    # Calculate stats
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    monthly_income = db.session.query(db.func.sum(Transaction.amount))\
        .filter(Transaction.user_id == current_user.id)\
        .filter(Transaction.type == 'income')\
        .filter(Transaction.date >= thirty_days_ago).scalar() or 0
    
    monthly_expense = db.session.query(db.func.sum(Transaction.amount))\
        .filter(Transaction.user_id == current_user.id)\
        .filter(Transaction.type == 'expense')\
        .filter(Transaction.date >= thirty_days_ago).scalar() or 0
    
    # Expense by category (last 7 days)
    week_ago = datetime.utcnow() - timedelta(days=7)
    expenses_by_category = db.session.query(
        Category.name,
        Category.color,
        db.func.sum(Transaction.amount)
    ).join(Transaction).filter(
        Transaction.user_id == current_user.id,
        Transaction.type == 'expense',
        Transaction.date >= week_ago
    ).group_by(Category.id).all()
    
    # Chart data for last 7 days
    chart_labels = []
    chart_income = []
    chart_expense = []
    for i in range(7):
        day = datetime.utcnow() - timedelta(days=6-i)
        day_start = day.replace(hour=0, minute=0, second=0)
        day_end = day.replace(hour=23, minute=59, second=59)
        chart_labels.append(day.strftime('%a'))
        
        day_income = db.session.query(db.func.sum(Transaction.amount))\
            .filter(Transaction.user_id == current_user.id)\
            .filter(Transaction.type == 'income')\
            .filter(Transaction.date >= day_start, Transaction.date <= day_end).scalar() or 0
        chart_income.append(float(day_income))
        
        day_expense = db.session.query(db.func.sum(Transaction.amount))\
            .filter(Transaction.user_id == current_user.id)\
            .filter(Transaction.type == 'expense')\
            .filter(Transaction.date >= day_start, Transaction.date <= day_end).scalar() or 0
        chart_expense.append(float(day_expense))
    
    return render_template('dashboard.html',
        total_balance=total_balance,
        monthly_income=monthly_income,
        monthly_expense=monthly_expense,
        recent_transactions=recent_transactions,
        accounts=accounts,
        budgets=budgets,
        goals=goals,
        chart_labels=chart_labels,
        chart_income=chart_income,
        chart_expense=chart_expense,
        expenses_by_category=expenses_by_category
    )

# ============================================================
# Accounts
# ============================================================

@main_bp.route('/accounts')
@login_required
def accounts():
    accounts_list = Account.query.filter_by(user_id=current_user.id).all()
    return render_template('accounts.html', accounts=accounts_list)

@main_bp.route('/accounts/add', methods=['GET', 'POST'])
@login_required
def add_account():
    if request.method == 'POST':
        account = Account(
            user_id=current_user.id,
            name=request.form.get('name'),
            account_type=request.form.get('account_type'),
            balance=float(request.form.get('balance', 0)),
            icon=request.form.get('icon', 'fa-wallet'),
            color=request.form.get('color', '#3498db')
        )
        db.session.add(account)
        db.session.commit()
        flash('Account created successfully!', 'success')
        return redirect(url_for('main.accounts'))
    return render_template('account_form.html', account=None)

@main_bp.route('/accounts/<int:account_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_account(account_id):
    account = Account.query.filter_by(id=account_id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        account.name = request.form.get('name')
        account.account_type = request.form.get('account_type')
        account.balance = float(request.form.get('balance', 0))
        account.icon = request.form.get('icon', 'fa-wallet')
        account.color = request.form.get('color', '#3498db')
        db.session.commit()
        flash('Account updated successfully!', 'success')
        return redirect(url_for('main.accounts'))
    return render_template('account_form.html', account=account)

@main_bp.route('/accounts/<int:account_id>/delete', methods=['POST'])
@login_required
def delete_account(account_id):
    account = Account.query.filter_by(id=account_id, user_id=current_user.id).first_or_404()
    db.session.delete(account)
    db.session.commit()
    flash('Account deleted successfully!', 'success')
    return redirect(url_for('main.accounts'))

# ============================================================
# Categories
# ============================================================

@main_bp.route('/categories')
@login_required
def categories():
    income_categories = Category.query.filter_by(user_id=current_user.id, type='income').all()
    expense_categories = Category.query.filter_by(user_id=current_user.id, type='expense').all()
    return render_template('categories.html', income_categories=income_categories, expense_categories=expense_categories)

@main_bp.route('/categories/add', methods=['POST'])
@login_required
def add_category():
    category = Category(
        user_id=current_user.id,
        name=request.form.get('name'),
        type=request.form.get('type'),
        icon=request.form.get('icon', 'fa-tag'),
        color=request.form.get('color', '#3498db')
    )
    db.session.add(category)
    db.session.commit()
    flash('Category created successfully!', 'success')
    return redirect(request.referrer or url_for('main.categories'))

@main_bp.route('/categories/<int:category_id>/delete', methods=['POST'])
@login_required
def delete_category(category_id):
    category = Category.query.filter_by(id=category_id, user_id=current_user.id).first_or_404()
    db.session.delete(category)
    db.session.commit()
    flash('Category deleted successfully!', 'success')
    return redirect(request.referrer or url_for('main.categories'))

# ============================================================
# Transactions
# ============================================================

@main_bp.route('/transactions')
@login_required
def transactions():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    query = Transaction.query.filter_by(user_id=current_user.id)
    
    # Filters
    type_filter = request.args.get('type')
    account_filter = request.args.get('account')
    category_filter = request.args.get('category')
    
    if type_filter:
        query = query.filter_by(type=type_filter)
    if account_filter:
        query = query.filter_by(account_id=account_filter)
    if category_filter:
        query = query.filter_by(category_id=category_filter)
    
    transactions_list = query.order_by(Transaction.date.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    categories = Category.query.filter_by(user_id=current_user.id).all()
    
    return render_template('transactions.html', transactions=transactions_list, accounts=accounts, categories=categories)

@main_bp.route('/transactions/add', methods=['GET', 'POST'])
@login_required
def add_transaction():
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    categories = Category.query.filter_by(user_id=current_user.id).all()
    
    if request.method == 'POST':
        transaction_type = request.form.get('type')
        amount = float(request.form.get('amount'))
        account_id = request.form.get('account_id', type=int)
        category_id = request.form.get('category_id', type=int)
        
        # Update account balance
        account = Account.query.filter_by(id=account_id, user_id=current_user.id).first()
        if account:
            if transaction_type == 'income':
                account.balance += amount
            else:
                account.balance -= amount
            db.session.add(account)
        
        transaction = Transaction(
            user_id=current_user.id,
            account_id=account_id,
            category_id=category_id,
            type=transaction_type,
            amount=amount,
            description=request.form.get('description'),
            date=datetime.strptime(request.form.get('date'), '%Y-%m-%d') if request.form.get('date') else datetime.utcnow()
        )
        db.session.add(transaction)
        db.session.commit()
        
        flash('Transaction added successfully!', 'success')
        return redirect(url_for('main.transactions'))
    
    return render_template('transaction_form.html', transaction=None, accounts=accounts, categories=categories)

@main_bp.route('/transactions/<int:transaction_id>/delete', methods=['POST'])
@login_required
def delete_transaction(transaction_id):
    transaction = Transaction.query.filter_by(id=transaction_id, user_id=current_user.id).first_or_404()
    
    # Reverse account balance
    account = Account.query.filter_by(id=transaction.account_id, user_id=current_user.id).first()
    if account:
        if transaction.type == 'income':
            account.balance -= transaction.amount
        else:
            account.balance += transaction.amount
        db.session.add(account)
    
    db.session.delete(transaction)
    db.session.commit()
    flash('Transaction deleted successfully!', 'success')
    return redirect(url_for('main.transactions'))

# ============================================================
# Budgets
# ============================================================

@main_bp.route('/budgets')
@login_required
def budgets():
    budgets_list = Budget.query.filter_by(user_id=current_user.id).all()
    categories = Category.query.filter_by(user_id=current_user.id, type='expense').all()
    return render_template('budgets.html', budgets=budgets_list, categories=categories)

@main_bp.route('/budgets/add', methods=['POST'])
@login_required
def add_budget():
    budget = Budget(
        user_id=current_user.id,
        category_id=request.form.get('category_id', type=int),
        amount=float(request.form.get('amount')),
        period=request.form.get('period', 'monthly')
    )
    db.session.add(budget)
    db.session.commit()
    flash('Budget created successfully!', 'success')
    return redirect(url_for('main.budgets'))

@main_bp.route('/budgets/<int:budget_id>/delete', methods=['POST'])
@login_required
def delete_budget(budget_id):
    budget = Budget.query.filter_by(id=budget_id, user_id=current_user.id).first_or_404()
    db.session.delete(budget)
    db.session.commit()
    flash('Budget deleted successfully!', 'success')
    return redirect(url_for('main.budgets'))

# ============================================================
# Savings Goals
# ============================================================

@main_bp.route('/savings-goals')
@login_required
def savings_goals():
    goals = SavingsGoal.query.filter_by(user_id=current_user.id).all()
    return render_template('savings_goals.html', goals=goals)

@main_bp.route('/savings-goals/add', methods=['POST'])
@login_required
def add_savings_goal():
    goal = SavingsGoal(
        user_id=current_user.id,
        name=request.form.get('name'),
        target_amount=float(request.form.get('target_amount')),
        current_amount=float(request.form.get('current_amount', 0)),
        deadline=datetime.strptime(request.form.get('deadline'), '%Y-%m-%d') if request.form.get('deadline') else None,
        icon=request.form.get('icon', 'fa-piggy-bank'),
        color=request.form.get('color', '#2ecc71')
    )
    db.session.add(goal)
    db.session.commit()
    flash('Savings goal created successfully!', 'success')
    return redirect(url_for('main.savings_goals'))

@main_bp.route('/savings-goals/<int:goal_id>/add-funds', methods=['POST'])
@login_required
def add_funds_to_goal(goal_id):
    goal = SavingsGoal.query.filter_by(id=goal_id, user_id=current_user.id).first_or_404()
    amount = float(request.form.get('amount', 0))
    goal.current_amount += amount
    db.session.commit()
    flash(f'Added ৳{amount:,.0f} to your savings goal!', 'success')
    return redirect(url_for('main.savings_goals'))

@main_bp.route('/savings-goals/<int:goal_id>/delete', methods=['POST'])
@login_required
def delete_savings_goal(goal_id):
    goal = SavingsGoal.query.filter_by(id=goal_id, user_id=current_user.id).first_or_404()
    db.session.delete(goal)
    db.session.commit()
    flash('Savings goal deleted successfully!', 'success')
    return redirect(url_for('main.savings_goals'))

# ============================================================
# Reports
# ============================================================

@main_bp.route('/reports')
@login_required
def reports():
    # Monthly report data
    monthly_stats = []
    for i in range(6):
        month_start = (datetime.utcnow() - timedelta(days=i*30)).replace(day=1, hour=0, minute=0, second=0)
        if month_start.month == 12:
            month_end = month_start.replace(year=month_start.year+1, month=1)
        else:
            month_end = month_start.replace(month=month_start.month+1)
        
        income = db.session.query(db.func.sum(Transaction.amount))\
            .filter(Transaction.user_id == current_user.id)\
            .filter(Transaction.type == 'income')\
            .filter(Transaction.date >= month_start, Transaction.date < month_end).scalar() or 0
        
        expense = db.session.query(db.func.sum(Transaction.amount))\
            .filter(Transaction.user_id == current_user.id)\
            .filter(Transaction.type == 'expense')\
            .filter(Transaction.date >= month_start, Transaction.date < month_end).scalar() or 0
        
        monthly_stats.insert(0, {
            'month': month_start.strftime('%B %Y'),
            'income': float(income),
            'expense': float(expense)
        })
    
    return render_template('reports.html', monthly_stats=monthly_stats)

# ============================================================
# Settings
# ============================================================

@main_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    if request.method == 'POST':
        if request.form.get('new_password'):
            if current_user.check_password(request.form.get('current_password')):
                current_user.set_password(request.form.get('new_password'))
                db.session.commit()
                flash('Password updated successfully!', 'success')
            else:
                flash('Current password is incorrect.', 'danger')
        
        if request.form.get('full_name'):
            current_user.full_name = request.form.get('full_name')
            db.session.commit()
            flash('Profile updated successfully!', 'success')
        
        return redirect(url_for('main.settings'))
    
    return render_template('settings.html')
