"""
Message handler.
Filters direct messages and extracts sender/text information.
"""
from datetime import datetime

from telegram import Update


def is_direct_message(update: Update) -> bool:
    """
    Check if an update contains a direct (private) message.

    Args:
        update: Telegram update object

    Returns:
        True if message is a direct message, False otherwise
    """
    return update.message.chat.type == 'private'


def extract_sender(update: Update) -> str:
    """
    Extract sender name from update.
    Tries: first_name + last_name, then username, then user_id.

    Args:
        update: Telegram update object

    Returns:
        Sender name or ID as string
    """
    user = update.message.from_user

    # Try first_name + last_name
    if user.first_name:
        if user.last_name:
            return f"{user.first_name} {user.last_name}"
        return user.first_name

    # Try username
    if user.username:
        return user.username

    # Fall back to user ID
    return str(user.id)


def extract_message_text(update: Update) -> str:
    """
    Extract message text from update.

    Args:
        update: Telegram update object

    Returns:
        Message text
    """
    return update.message.text


def extract_message_timestamp(update: Update) -> datetime:
    """
    Extract message timestamp from update.

    Args:
        update: Telegram update object

    Returns:
        Datetime of message
    """
    return update.message.date
