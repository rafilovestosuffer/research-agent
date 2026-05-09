"""
Custom Flask template filters.
"""
from datetime import datetime, date
from flask import Markup


def format_datetime(value, format='%B %d, %Y at %I:%M %p'):
    """Format datetime for display."""
    if not value:
        return ''
    if isinstance(value, str):
        try:
            value = datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            return value
    return value.strftime(format)


def time_ago(value):
    """Display relative time (e.g., '2 hours ago')."""
    if not value:
        return ''
    
    now = datetime.now()
    if isinstance(value, date):
        now = datetime.combine(now, datetime.min.time())
    
    diff = now - value
    
    seconds = diff.total_seconds()
    if seconds < 60:
        return 'just now'
    elif seconds < 3600:
        minutes = int(seconds / 60)
        return f'{minutes} minute{"s" if minutes != 1 else ""} ago'
    elif seconds < 86400:
        hours = int(seconds / 3600)
        return f'{hours} hour{"s" if hours != 1 else ""} ago'
    elif seconds < 604800:
        days = int(seconds / 86400)
        return f'{days} day{"s" if days != 1 else ""} ago'
    else:
        return format_datetime(value, '%B %d, %Y')


def money(value, symbol='$'):
    """Format number as money."""
    if value is None:
        return f'{symbol}0.00'
    return f'{symbol}{value:,.2f}'


def highlight_search(text, query):
    """Highlight search query in text."""
    if not query or not text:
        return text
    return Markup(text.replace(query, f'<mark>{query}</mark>'))


def status_badge(status):
    """Generate Bootstrap badge for status."""
    colors = {
        'active': 'success',
        'pending': 'warning',
        'inactive': 'secondary',
        'error': 'danger'
    }
    color = colors.get(status, 'secondary')
    return Markup(f'<span class="badge bg-{color}">{status.title()}</span>')