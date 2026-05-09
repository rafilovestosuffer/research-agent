"""
Utility functions for the Finance Tracker application.
"""
import re
from datetime import datetime, timedelta
from decimal import Decimal


def validate_email(email):
    """Validate email address format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def format_currency(amount, currency='USD'):
    """Format amount as currency string."""
    if currency == 'USD':
        return f"${amount:,.2f}"
    return f"{amount:,.2f} {currency}"


def parse_currency(value):
    """Parse currency string to Decimal."""
    if isinstance(value, (int, float, Decimal)):
        return Decimal(str(value))
    cleaned = re.sub(r'[^\d.-]', '', str(value))
    return Decimal(cleaned) if cleaned else Decimal('0')


def calculate_percentage(part, total):
    """Calculate percentage of part to total."""
    if total == 0:
        return 0
    return round((part / total) * 100, 2)


def get_date_range(range_type='month'):
    """Get start and end dates for common ranges."""
    end_date = datetime.now().date()
    
    if range_type == 'week':
        start_date = end_date - timedelta(days=7)
    elif range_type == 'month':
        start_date = end_date.replace(day=1)
    elif range_type == 'quarter':
        month = (end_date.month - 1) // 3 * 3 + 1
        start_date = end_date.replace(month=month, day=1)
    elif range_type == 'year':
        start_date = end_date.replace(month=1, day=1)
    else:
        start_date = end_date - timedelta(days=30)
    
    return start_date, end_date


def sanitize_filename(filename):
    """Sanitize filename for safe storage."""
    return re.sub(r'[^\w\s.-]', '', filename).strip()


def truncate_string(text, length=50):
    """Truncate string to specified length."""
    if len(text) <= length:
        return text
    return text[:length-3] + '...'


def generate_slug(text):
    """Generate URL-friendly slug from text."""
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '')
    text = re.sub(r'[-\s]+', '-', text)
    return text.strip('-')