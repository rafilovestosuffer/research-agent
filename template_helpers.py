"""
Helper functions for Flask templates.
"""
from datetime import datetime
from utils import format_currency, calculate_percentage


def register_template_helpers(app):
    """Register custom template filters and functions."""
    
    @app.template_filter('currency')
    def currency_filter(amount):
        """Format amount as currency."""
        return format_currency(amount)
    
    @app.template_filter('percentage')
    def percentage_filter(part, total):
        """Calculate and format percentage."""
        return f"{calculate_percentage(part, total)}%"
    
    @app.template_filter('date_format')
    def date_format_filter(date, format='%B %d, %Y'):
        """Format date for display."""
        if isinstance(date, str):
            try:
                date = datetime.strptime(date, '%Y-%m-%d')
            except ValueError:
                return date
        return date.strftime(format) if date else ''
    
    @app.template_filter('truncate')
    def truncate_filter(text, length=50):
        """Truncate text for display."""
        if len(text) <= length:
            return text
        return text[:length-3] + '...'
    
    @app.context_processor
    def inject_utilities():
        """Inject utility functions into all templates."""
        return {
            'format_currency': format_currency,
            'calculate_percentage': calculate_percentage,
            'now': datetime.now
        }