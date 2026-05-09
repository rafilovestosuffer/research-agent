"""
Custom exception classes for Finance Tracker.
"""


class FinanceTrackerError(Exception):
    """Base exception for Finance Tracker application."""
    
    def __init__(self, message, status_code=500):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class ValidationError(FinanceTrackerError):
    """Raised when input validation fails."""
    
    def __init__(self, message):
        super().__init__(message, status_code=400)


class AuthenticationError(FinanceTrackerError):
    """Raised when authentication fails."""
    
    def __init__(self, message="Authentication required"):
        super().__init__(message, status_code=401)


class AuthorizationError(FinanceTrackerError):
    """Raised when user lacks permission."""
    
    def __init__(self, message="Permission denied"):
        super().__init__(message, status_code=403)


class ResourceNotFoundError(FinanceTrackerError):
    """Raised when a requested resource is not found."""
    
    def __init__(self, resource_type, resource_id):
        message = f"{resource_type} with ID {resource_id} not found"
        super().__init__(message, status_code=404)


class DuplicateResourceError(FinanceTrackerError):
    """Raised when attempting to create a duplicate resource."""
    
    def __init__(self, resource_type, identifier):
        message = f"{resource_type} with {identifier} already exists"
        super().__init__(message, status_code=409)


class DatabaseError(FinanceTrackerError):
    """Raised when a database operation fails."""
    
    def __init__(self, message="Database operation failed"):
        super().__init__(message, status_code=500)


class ExternalServiceError(FinanceTrackerError):
    """Raised when an external service call fails."""
    
    def __init__(self, service_name, message):
        full_message = f"{service_name} service error: {message}"
        super().__init__(full_message, status_code=502)