"""
Data validation schemas for Finance Tracker.
"""
from wtforms import Form, StringField, PasswordField, DecimalField, SelectField, DateField, BooleanField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Optional, EqualTo


class LoginForm(Form):
    """Form for user login."""
    email = StringField('Email', validators=[
        DataRequired(message='Email is required'),
        Email(message='Invalid email address')
    ])
    password = PasswordField('Password', validators=[
        DataRequired(message='Password is required')
    ])
    remember_me = BooleanField('Remember Me')


class RegisterForm(Form):
    """Form for user registration."""
    username = StringField('Username', validators=[
        DataRequired(message='Username is required'),
        Length(min=3, max=80, message='Username must be 3-80 characters')
    ])
    email = StringField('Email', validators=[
        DataRequired(message='Email is required'),
        Email(message='Invalid email address')
    ])
    password = PasswordField('Password', validators=[
        DataRequired(message='Password is required'),
        Length(min=8, message='Password must be at least 8 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(message='Please confirm your password'),
        EqualTo('password', message='Passwords must match')
    ])


class AccountForm(Form):
    """Form for creating/editing accounts."""
    name = StringField('Account Name', validators=[
        DataRequired(message='Account name is required'),
        Length(min=1, max=100)
    ])
    account_type = SelectField('Account Type', validators=[
        DataRequired()
    ], choices=[
        ('checking', 'Checking'),
        ('savings', 'Savings'),
        ('credit', 'Credit Card'),
        ('investment', 'Investment'),
        ('cash', 'Cash'),
        ('other', 'Other')
    ])
    balance = DecimalField('Initial Balance', validators=[
        Optional()
    ], default=0.00)
    currency = StringField('Currency', validators=[
        Optional()
    ], default='USD')


class TransactionForm(Form):
    """Form for creating/editing transactions."""
    account_id = SelectField('Account', validators=[DataRequired()])
    amount = DecimalField('Amount', validators=[
        DataRequired(message='Amount is required'),
        NumberRange(min=0.01, message='Amount must be positive')
    ])
    transaction_type = SelectField('Type', validators=[DataRequired()])
    category_id = SelectField('Category', validators=[DataRequired()])
    description = StringField('Description', validators=[Optional(), Length(max=255)])
    date = DateField('Date', validators=[DataRequired()])
    notes = StringField('Notes', validators=[Optional()])


class BudgetForm(Form):
    """Form for creating/editing budgets."""
    name = StringField('Budget Name', validators=[
        DataRequired(message='Budget name is required')
    ])
    amount = DecimalField('Budget Amount', validators=[
        DataRequired(),
        NumberRange(min=0.01, message='Amount must be positive')
    ])
    period = SelectField('Period', validators=[DataRequired()])
    alert_threshold = DecimalField('Alert Threshold (%)', validators=[
        Optional(),
        NumberRange(min=0, max=100)
    ])
    alert_enabled = BooleanField('Enable Alerts')


class CategoryForm(Form):
    """Form for creating/editing categories."""
    name = StringField('Category Name', validators=[
        DataRequired(message='Category name is required')
    ])
    category_type = SelectField('Type', validators=[DataRequired()])
    icon = StringField('Icon', validators=[Optional(), Length(max=10)])