"""
File logger.
Appends formatted messages to MESSAGES.txt file.
"""


def log_message(message: str, file_path: str = "MESSAGES.txt") -> None:
    """
    Append a message to the messages file.

    Args:
        message: Formatted message string to log
        file_path: Path to messages file (default: MESSAGES.txt)
    """
    with open(file_path, 'a') as f:
        f.write(message + '\n')
