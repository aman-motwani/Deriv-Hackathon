"""Utility functions for the application."""

from datetime import datetime


def format_response(data, status='success'):
    """Format a response with timestamp and status.
    
    Args:
        data: Response data
        status: success or error
    
    Returns:
        dict formatted response
    """
    return {
        'status': status,
        'timestamp': datetime.utcnow().isoformat(),
        'data': data
    }


def validate_request(required_fields, data):
    """Validate that required fields are present in request data.
    
    Args:
        required_fields: list of required field names
        data: request data dict
    
    Returns:
        tuple (is_valid, error_message)
    """
    if not data:
        return False, "No data provided"
    
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        return False, f"Missing required fields: {', '.join(missing_fields)}"
    
    return True, None


def log_request(method, endpoint, data):
    """Log request details for monitoring.
    
    Args:
        method: HTTP method
        endpoint: API endpoint
        data: Request data
    """
    timestamp = datetime.utcnow().isoformat()
    log_entry = f"[{timestamp}] {method} {endpoint}"
    print(log_entry)
    return log_entry


def parse_numeric(value, default=0):
    """Safely parse a numeric value.
    
    Args:
        value: value to parse
        default: default if parsing fails
    
    Returns:
        float or default
    """
    try:
        return float(value)
    except (ValueError, TypeError):
        return default


def format_percentage(value, decimal_places=2):
    """Format a value as a percentage string.
    
    Args:
        value: numeric value
        decimal_places: decimal places to display
    
    Returns:
        formatted percentage string
    """
    return f"{value:.{decimal_places}f}%"


def get_market_sentiment_emoji(sentiment):
    """Get emoji representation of market sentiment.
    
    Args:
        sentiment: 'bullish', 'bearish', or 'neutral'
    
    Returns:
        emoji string
    """
    emojis = {
        'bullish': '📈',
        'bearish': '📉',
        'neutral': '➡️'
    }
    return emojis.get(sentiment, '❓')
