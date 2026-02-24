"""
File downloader.
Handles downloading and saving files from Telegram messages with timestamps.
"""
from datetime import datetime
from pathlib import Path
from typing import Optional, Tuple

from telegram import File, PhotoSize


def create_downloads_directory(directory: str = "downloads") -> str:
    """
    Create downloads directory if it doesn't exist.

    Args:
        directory: Path to downloads directory (default: downloads)

    Returns:
        Path to the downloads directory
    """
    download_path = Path(directory)
    download_path.mkdir(exist_ok=True)
    return str(download_path)


def get_file_extension(file_obj: Optional[object]) -> str:
    """
    Extract file extension from Telegram file object.

    Args:
        file_obj: Telegram file object (File, PhotoSize, Document, etc.)

    Returns:
        File extension without dot (e.g., 'jpg', 'pdf', 'mp3')
    """
    if not file_obj:
        return "bin"

    # Try to get file_name attribute first
    if hasattr(file_obj, "file_name") and file_obj.file_name:
        file_name = file_obj.file_name
        if "." in file_name:
            return file_name.rsplit(".", 1)[1].lower()

    # Try to get mime_type and map to extension
    if hasattr(file_obj, "mime_type") and file_obj.mime_type:
        mime_to_ext = {
            "image/jpeg": "jpg",
            "image/png": "png",
            "image/gif": "gif",
            "image/webp": "webp",
            "application/pdf": "pdf",
            "audio/mpeg": "mp3",
            "audio/wav": "wav",
            "audio/ogg": "ogg",
            "video/mp4": "mp4",
            "video/quicktime": "mov",
            "text/plain": "txt",
        }
        return mime_to_ext.get(file_obj.mime_type, "bin")

    return "bin"


def get_file_name_and_type(update) -> Tuple[str, str]:
    """
    Extract file name and type from Telegram update.

    Args:
        update: Telegram update object

    Returns:
        Tuple of (file_name, file_type) where file_type is 'photo', 'document', etc.
    """
    message = update.message

    # Check for photo
    if message.photo:
        return "photo", "photo"

    # Check for document
    if message.document:
        file_name = message.document.file_name or "document"
        return file_name, "document"

    # Check for audio
    if message.audio:
        file_name = message.audio.file_name or "audio"
        return file_name, "audio"

    # Check for video
    if message.video:
        file_name = message.video.file_name or "video"
        return file_name, "video"

    # Check for animation (GIF)
    if message.animation:
        file_name = message.animation.file_name or "animation"
        return file_name, "animation"

    # Check for voice message
    if message.voice:
        return "voice", "voice"

    # Check for video note
    if message.video_note:
        return "video_note", "video_note"

    return "file", "unknown"


def generate_timestamped_filename(
    original_name: str, file_type: str, timestamp: datetime
) -> str:
    """
    Generate a timestamped filename with proper extension.

    Args:
        original_name: Original file name or type
        file_type: Type of file (photo, document, etc.)
        timestamp: Message timestamp

    Returns:
        Filename with timestamp: {name}_{YYYYMMDD_HHMMSS}.{ext}
    """
    # Format timestamp as YYYYMMDD_HHMMSS
    timestamp_str = timestamp.strftime("%Y%m%d_%H%M%S")

    # Extract extension from original name if available
    actual_ext = None
    if "." in original_name:
        actual_ext = original_name.rsplit(".", 1)[1].lower()

    # Clean original name (remove existing extension)
    clean_name = original_name.rsplit(".", 1)[0] if "." in original_name else original_name
    clean_name = clean_name.replace(" ", "_").lower()

    # If we have actual extension, use it; otherwise map from file type
    if actual_ext:
        ext = actual_ext
    else:
        # Map file types to default extensions
        type_to_ext = {
            "photo": "jpg",
            "document": "bin",
            "audio": "mp3",
            "video": "mp4",
            "animation": "gif",
            "voice": "ogg",
            "video_note": "mp4",
        }
        ext = type_to_ext.get(file_type, "bin")

    return f"{clean_name}_{timestamp_str}.{ext}"


async def download_and_save_file(
    bot, file_obj: Optional[object], file_name: str, download_dir: str = "downloads"
) -> Optional[str]:
    """
    Download a file from Telegram and save it locally.

    Args:
        bot: Telegram bot instance
        file_obj: Telegram file object (Document, Audio, Video, etc.)
        file_name: Target filename with extension
        download_dir: Directory to save file (default: downloads)

    Returns:
        Path to saved file, or None if file_obj is invalid
    """
    if not file_obj:
        return None

    # Get Telegram File object
    try:
        telegram_file: File = await bot.get_file(file_obj.file_id)
    except Exception:
        return None

    # Create downloads directory if needed
    download_path = Path(download_dir)
    download_path.mkdir(exist_ok=True)

    # Save file
    file_path = download_path / file_name
    await telegram_file.download_to_drive(str(file_path))

    return str(file_path)
