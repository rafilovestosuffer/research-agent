"""
API Routes - RESTful API Endpoints
"""

from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from extensions import db
from models import User, Account, Transaction, Budget, SavingsGoal, Category

api_bp = Blueprint('api', __name__)

@api_bp.route('/health')
def health():
    return jsonify({'status': 'ok', 'timestamp': datetime.utcnow().isoformat()})

@api_bp.route('/accounts', methods=['GET'])
@login_required
def get_accounts():
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    return jsonify([a.to_dict() for a in accounts])

@api_bp.route('/accounts', methods=['POST'])
@login_required
def create_account():
    data = request.get_json()
    account = Account(
        user_id=current_user.id,
        name=data.get('name'),
        account_type=data.get('account_type'),
        balance=data.get('balance', 0),
        icon=data.get('icon', 'fa-wallet'),
        color=data.get('color', '#3498db')
    )
    db.session.add(account)
    db.session.commit()
    return jsonify(account.to_dict()), 201

@api_bp.route('/categories', methods=['GET'])
@login_required
def get_categories():
    categories = Category.query.filter_by(user_id=current_user.id).all()
    return jsonify([c.to_dict() for c in categories])

@api_bp.route('/transactions', methods=['GET'])
@login_required
def get_transactions():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    query = Transaction.query.filter_by(user_id=current_user.id)
    
    trans_type = request.args.get('type')
    if trans_type:
        query = query.filter_by(type=trans_type)
    
    transactions = query.order_by(Transaction.date.desc()).paginate(page=page, per_page=per_page)
    
    return jsonify({
        'items': [t.to_dict() for t in transactions.items],
        'total': transactions.total,
        'pages': transactions.pages,
        'current_page': page
    })

@api_bp.route('/transactions', methods=['POST'])
@login_required
def create_transaction():
    data = request.get_json()
    
    transaction = Transaction(
        user_id=current_user.id,
        account_id=data.get('account_id'),
        category_id=data.get('category_id'),
        type=data.get('type'),
        amount=float(data.get('amount')),
        description=data.get('description', ''),
        date=datetime.fromisoformat(data.get('date')) if data.get('date') else datetime.now()
    )
    
    if data.get('account_id'):
        account = Account.query.get(data['account_id'])
        if account:
            if transaction.type == 'income':
                account.balance += transaction.amount
            elif transaction.type == 'expense':
                account.balance -= transaction.amount
    
    db.session.add(transaction)
    db.session.commit()
    return jsonify(transaction.to_dict()), 201

@api_bp.route('/stats', methods=['GET'])
@login_required
def get_stats():
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    total_balance = sum(a.balance for a in accounts)
    
    month_start = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    
    monthly_income = db.session.query(db.func.sum(Transaction.amount))\
        .filter(Transaction.user_id == current_user.id,
                Transaction.type == 'income',
                Transaction.date >= month_start).scalar() or 0
    
    monthly_expense = db.session.query(db.func.sum(Transaction.amount))\
        .filter(Transaction.user_id == current_user.id,
                Transaction.type == 'expense',
                Transaction.date >= month_start).scalar() or 0
    
    return jsonify({
        'total_balance': total_balance,
        'monthly_income': float(monthly_income),
        'monthly_expense': float(monthly_expense)
    })
