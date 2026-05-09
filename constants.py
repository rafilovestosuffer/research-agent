"""
Constants used throughout the Finance Tracker application.
"""

# Account Types
ACCOUNT_TYPES = [
    ('checking', 'Checking Account'),
    ('savings', 'Savings Account'),
    ('credit', 'Credit Card'),
    ('investment', 'Investment Account'),
    ('cash', 'Cash'),
    ('other', 'Other')
]

# Transaction Types
TRANSACTION_TYPES = [
    ('income', 'Income'),
    ('expense', 'Expense'),
    ('transfer', 'Transfer')
]

# Transaction Categories - Default
DEFAULT_EXPENSE_CATEGORIES = [
    ('food', 'Food & Dining', '🍽️'),
    ('transport', 'Transportation', '🚗'),
    ('utilities', 'Utilities', '💡'),
    ('entertainment', 'Entertainment', '🎬'),
    ('shopping', 'Shopping', '🛒'),
    ('health', 'Health & Medical', '🏥'),
    ('education', 'Education', '📚'),
    ('personal', 'Personal Care', '💆'),
    ('gifts', 'Gifts & Donations', '🎁'),
    ('other', 'Other Expenses', '📦')
]

DEFAULT_INCOME_CATEGORIES = [
    ('salary', 'Salary', '💰'),
    ('freelance', 'Freelance Income', '💼'),
    ('investment', 'Investment Returns', '📈'),
    ('bonus', 'Bonus', '🎉'),
    ('rental', 'Rental Income', '🏠'),
    ('other', 'Other Income', '💵')
]

# Budget Periods
BUDGET_PERIODS = [
    ('weekly', 'Weekly'),
    ('monthly', 'Monthly'),
    ('quarterly', 'Quarterly'),
    ('yearly', 'Yearly')
]

# Pagination
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

# Date Formats
DATE_FORMAT_DISPLAY = '%B %d, %Y'
DATE_FORMAT_SHORT = '%m/%d/%Y'
DATE_FORMAT_ISO = '%Y-%m-%d'

# Currency
DEFAULT_CURRENCY = 'USD'
SUPPORTED_CURRENCIES = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']

# Session
SESSION_TIMEOUT_HOURS = 24
MAX_LOGIN_ATTEMPTS = 5
LOGIN_LOCKOUT_MINUTES = 15

# File Upload
MAX_PROFILE_IMAGE_SIZE = 2 * 1024 * 1024  # 2MB
ALLOWED_PROFILE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Chart Colors
CHART_COLORS = [
    '#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0',
    '#9966FF', '#FF9F40', '#FF6384', '#C9CBCF'
]