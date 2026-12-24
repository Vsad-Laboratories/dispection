#!/usr/bin/env python3
"""Reusable validation functions for Dispection agents.

Use these instead of writing validation logic from scratch every time.
"""

import re
from typing import Optional, Union, List


def validate_email(email: str) -> bool:
    """Validate an email address format.

    Uses a regex that covers common email patterns without being overly strict.

    Args:
        email: Email address string to validate.

    Returns:
        True if the email appears valid, False otherwise.
    """
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_url(url: str, *, require_protocol: bool = True) -> bool:
    """Validate a URL format.

    Args:
        url: URL string to validate.
        require_protocol: If True, require http:// or https:// prefix.

    Returns:
        True if the URL appears valid, False otherwise.
    """
    if require_protocol:
        pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    else:
        pattern = r"^(https?://)?[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def validate_integer(value: Union[str, int]) -> Optional[int]:
    """Validate and convert to integer.

    Args:
        value: String or integer to validate.

    Returns:
        Integer value if valid, None otherwise.
    """
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def validate_positive_integer(value: Union[str, int]) -> Optional[int]:
    """Validate and convert to a positive integer.

    Args:
        value: String or integer to validate.

    Returns:
        Positive integer if valid, None otherwise.
    """
    int_val = validate_integer(value)
    if int_val is not None and int_val > 0:
        return int_val
    return None


def validate_choice(value: str, choices: List[str]) -> bool:
    """Validate that a value is one of the allowed choices.

    Args:
        value: The value to check.
        choices: List of allowed string values.

    Returns:
        True if the value is in the choices list, False otherwise.
    """
    return value in choices


def sanitize_path(path: str) -> str:
    """Remove potentially dangerous characters from a path string.

    This is a basic sanitization and does not guarantee safety.
    For real path security, use os.path or pathlib with proper checks.

    Args:
        path: Path string to sanitize.

    Returns:
        A sanitized path string with dangerous characters replaced.
    """
    # Replace potentially dangerous characters
    dangerous = '<>"&;|`'
    sanitized = path
    for char in dangerous:
        sanitized = sanitized.replace(char, "_")
    return sanitized