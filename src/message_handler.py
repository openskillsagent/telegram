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


def has_file(update: Update) -> bool:
    """
    Check if message contains any file or media.

    Args:
        update: Telegram update object

    Returns:
        True if message has file/media, False otherwise
    """
    message = update.message
    return bool(
        message.photo
        or message.document
        or message.audio
        or message.video
        or message.animation
        or message.voice
        or message.video_note
    )


def extract_file_type(update: Update) -> str:
    """
    Extract file type from message.

    Args:
        update: Telegram update object

    Returns:
        File type: 'photo', 'document', 'audio', 'video', 'animation', 'voice', 'video_note', or 'unknown'
    """
    message = update.message

    if message.photo:
        return "photo"
    elif message.document:
        return "document"
    elif message.audio:
        return "audio"
    elif message.video:
        return "video"
    elif message.animation:
        return "animation"
    elif message.voice:
        return "voice"
    elif message.video_note:
        return "video_note"

    return "unknown"


def extract_file_object(update: Update):
    """
    Extract file object from message.

    Args:
        update: Telegram update object

    Returns:
        File object (PhotoSize, Document, Audio, Video, etc.) or None
    """
    message = update.message

    if message.photo:
        return message.photo[-1]  # Use largest photo
    elif message.document:
        return message.document
    elif message.audio:
        return message.audio
    elif message.video:
        return message.video
    elif message.animation:
        return message.animation
    elif message.voice:
        return message.voice
    elif message.video_note:
        return message.video_note

    return None
