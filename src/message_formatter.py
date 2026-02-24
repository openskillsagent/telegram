"""
Message formatter.
Formats messages as: sender - timestamp - text or [FILE] entries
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


def format_file_message(
    sender: str, timestamp: datetime, file_name: str, file_type: str
) -> str:
    """
    Format a file message in the format: sender - timestamp - [FILE] type: file_name

    Args:
        sender: Name or ID of message sender
        timestamp: Datetime of when message was sent
        file_name: Name of the downloaded file (with timestamp and extension)
        file_type: Type of file (photo, document, audio, video, etc.)

    Returns:
        Formatted file message string
    """
    formatted_timestamp = timestamp.strftime("%Y-%m-%d %H:%M:%S")
    return f"{sender} - {formatted_timestamp} - [FILE] {file_type}: {file_name}"
