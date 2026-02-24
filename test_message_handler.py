"""
Unit tests for message handler.
Tests filtering direct messages and extracting sender/text.
"""
import unittest
from datetime import datetime
from unittest.mock import MagicMock


class TestMessageHandler(unittest.TestCase):
    """Test message handling functionality."""

    def test_is_direct_message_returns_true_for_direct_message(self):
        """Test that is_direct_message returns True for private messages."""
        from src.message_handler import is_direct_message

        # Mock Telegram update object with private chat
        update = MagicMock()
        update.message.chat.type = 'private'

        self.assertTrue(is_direct_message(update))

    def test_is_direct_message_returns_false_for_group_message(self):
        """Test that is_direct_message returns False for group messages."""
        from src.message_handler import is_direct_message

        # Mock Telegram update object with group chat
        update = MagicMock()
        update.message.chat.type = 'group'

        self.assertFalse(is_direct_message(update))

    def test_is_direct_message_returns_false_for_supergroup_message(self):
        """Test that is_direct_message returns False for supergroup messages."""
        from src.message_handler import is_direct_message

        # Mock Telegram update object with supergroup chat
        update = MagicMock()
        update.message.chat.type = 'supergroup'

        self.assertFalse(is_direct_message(update))

    def test_is_direct_message_returns_false_for_channel_message(self):
        """Test that is_direct_message returns False for channel messages."""
        from src.message_handler import is_direct_message

        # Mock Telegram update object with channel
        update = MagicMock()
        update.message.chat.type = 'channel'

        self.assertFalse(is_direct_message(update))

    def test_extract_sender_from_user_first_name(self):
        """Test extracting sender name from user first_name."""
        from src.message_handler import extract_sender

        update = MagicMock()
        update.message.from_user.first_name = "John"
        update.message.from_user.last_name = None

        sender = extract_sender(update)

        self.assertEqual(sender, "John")

    def test_extract_sender_from_user_first_and_last_name(self):
        """Test extracting sender with both first and last name."""
        from src.message_handler import extract_sender

        update = MagicMock()
        update.message.from_user.first_name = "John"
        update.message.from_user.last_name = "Doe"

        sender = extract_sender(update)

        self.assertEqual(sender, "John Doe")

    def test_extract_sender_uses_username_as_fallback(self):
        """Test that username is used if name is not available."""
        from src.message_handler import extract_sender

        update = MagicMock()
        update.message.from_user.first_name = None
        update.message.from_user.last_name = None
        update.message.from_user.username = "john_doe"

        sender = extract_sender(update)

        self.assertEqual(sender, "john_doe")

    def test_extract_sender_uses_user_id_as_last_fallback(self):
        """Test that user ID is used if name/username are not available."""
        from src.message_handler import extract_sender

        update = MagicMock()
        update.message.from_user.first_name = None
        update.message.from_user.last_name = None
        update.message.from_user.username = None
        update.message.from_user.id = 12345

        sender = extract_sender(update)

        self.assertEqual(sender, "12345")

    def test_extract_message_text(self):
        """Test extracting message text from update."""
        from src.message_handler import extract_message_text

        update = MagicMock()
        update.message.text = "Hello, this is a test message"

        text = extract_message_text(update)

        self.assertEqual(text, "Hello, this is a test message")

    def test_extract_message_timestamp(self):
        """Test extracting message timestamp from update."""
        from src.message_handler import extract_message_timestamp

        # Create a datetime object for comparison
        test_datetime = datetime(2026, 2, 24, 10, 30, 45)

        update = MagicMock()
        update.message.date = test_datetime

        timestamp = extract_message_timestamp(update)

        self.assertEqual(timestamp, test_datetime)


if __name__ == '__main__':
    unittest.main()
