"""
Message formatter.
Formats messages as: sender - timestamp - text
"""
from datetime import datetime


def format_message(sender: str, timestamp: datetime, text: str) -> str:
    """
    Format a message in the format: sender - timestamp - text

    Args:
        sender: Name or ID of message sender
        timestamp: Datetime of when message was sent
        text: Message content

    Returns:
        Formatted message string
    """
    formatted_timestamp = timestamp.strftime("%Y-%m-%d %H:%M:%S")
    return f"{sender} - {formatted_timestamp} - {text}"
