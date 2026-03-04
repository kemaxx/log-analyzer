# log_analyzer/utility.py
"""
Validation utilities for log parsing.
"""
from datetime import datetime

def is_date(date_str: str) -> bool:
    """
    Check if string is a valid date in YYYY-MM-DD format.
    
    Args:
        date_str: String to validate
        
    Returns:
        True if valid date, False otherwise
    """
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False

def is_time(time_str: str) -> bool:
    """
    Check if string is a valid time in HH:MM:SS format.
    
    Args:
        time_str: String to validate
        
    Returns:
        True if valid time, False otherwise
    """
    try:
        datetime.strptime(time_str, "%H:%M:%S")
        return True
    except (ValueError, TypeError):
        return False

def is_valid_level(level: str) -> bool:
    """
    Check if level is a recognized log level.
    
    Args:
        level: Log level string
        
    Returns:
        True if valid level, False otherwise
    """
    valid_levels = {"TRACE", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
    return level in valid_levels


__all__ = ['is_date', 'is_time', 'is_valid_level']