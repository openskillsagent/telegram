"""
Integration tests for the Telegram bot receiver.
Tests the full workflow of receiving and logging messages.
"""
import asyncio
import os
import tempfile
import unittest
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, patch


class TestIntegration(unittest.TestCase):
    """Test the full bot integration."""

    def test_full_message_pipeline(self):
        """Test the complete message pipeline: receive -> format -> log."""
        from src.env_loader import load_bot_token
        from src.file_logger import log_message
        from src.message_formatter import format_message
        from src.message_handler import (
            extract_message_text,
            extract_message_timestamp,
            extract_sender,
        )

        with tempfile.TemporaryDirectory() as tmpdir:
            # Setup
            env_file = os.path.join(tmpdir, '.env')
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            with open(env_file, 'w') as f:
                f.write('PRIVATE_BOT_TOKEN=test_token_123\n')

            # Test env loader
            token = load_bot_token(env_file)
            self.assertEqual(token, 'test_token_123')

            # Mock a Telegram update
            update = MagicMock()
            update.message.from_user.first_name = "Alice"
            update.message.from_user.last_name = "Smith"
            update.message.text = "Hello, this is a test message"
            update.message.date = datetime(2026, 2, 24, 10, 30, 45)
            update.message.chat.type = 'private'

            # Extract message components
            sender = extract_sender(update)
            timestamp = extract_message_timestamp(update)
            text = extract_message_text(update)

            self.assertEqual(sender, "Alice Smith")
            self.assertEqual(text, "Hello, this is a test message")

            # Format message
            formatted = format_message(sender, timestamp, text)
            expected_format = "Alice Smith - 2026-02-24 10:30:45 - Hello, this is a test message"
            self.assertEqual(formatted, expected_format)

            # Log message
            log_message(formatted, messages_file)

            # Verify file was created and contains message
            self.assertTrue(os.path.exists(messages_file))
            with open(messages_file, 'r') as f:
                content = f.read()
            self.assertIn(expected_format, content)

    def test_multiple_messages_logged_in_order(self):
        """Test that multiple messages are logged in correct order."""
        from src.file_logger import log_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            messages = [
                "Alice - 2026-02-24 10:00:00 - First message",
                "Bob - 2026-02-24 10:05:00 - Second message",
                "Charlie - 2026-02-24 10:10:00 - Third message",
            ]

            for msg in messages:
                log_message(msg, messages_file)

            with open(messages_file, 'r') as f:
                lines = f.readlines()

            self.assertEqual(len(lines), 3)
            for i, expected in enumerate(messages):
                self.assertEqual(lines[i].strip(), expected)

    def test_message_with_special_content_preserved(self):
        """Test that messages with special characters are preserved."""
        from src.file_logger import log_message
        from src.message_formatter import format_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            timestamp = datetime(2026, 2, 24, 12, 0, 0)
            text = "Testing: @mention, #hashtag, emoji 🎉, code: print('hello')"

            formatted = format_message("testuser", timestamp, text)
            log_message(formatted, messages_file)

            with open(messages_file, 'r') as f:
                content = f.read()

            self.assertIn("@mention", content)
            self.assertIn("#hashtag", content)
            self.assertIn("emoji 🎉", content)
            self.assertIn("print('hello')", content)

    def test_file_message_pipeline(self):
        """Test the complete file message pipeline: receive -> format -> log."""
        from src.file_logger import log_message
        from src.message_formatter import format_file_message
        from src.message_handler import (
            extract_file_type,
            extract_message_timestamp,
            extract_sender,
            has_file,
        )

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            # Mock a Telegram update with photo
            update = MagicMock()
            update.message.from_user.first_name = "Bob"
            update.message.from_user.last_name = "Jones"
            update.message.photo = [MagicMock()]
            update.message.document = None
            update.message.audio = None
            update.message.video = None
            update.message.animation = None
            update.message.voice = None
            update.message.video_note = None
            update.message.text = None
            update.message.date = datetime(2026, 2, 24, 15, 45, 30)
            update.message.chat.type = 'private'

            # Verify it's detected as a file message
            self.assertTrue(has_file(update))

            # Extract components
            sender = extract_sender(update)
            timestamp = extract_message_timestamp(update)
            file_type = extract_file_type(update)

            self.assertEqual(sender, "Bob Jones")
            self.assertEqual(file_type, "photo")

            # Format file message
            file_name = "photo_20260224_154530.jpg"
            formatted = format_file_message(sender, timestamp, file_name, file_type)
            expected_format = "Bob Jones - 2026-02-24 15:45:30 - [FILE] photo: photo_20260224_154530.jpg"
            self.assertEqual(formatted, expected_format)

            # Log message
            log_message(formatted, messages_file)

            # Verify file was created and contains message
            self.assertTrue(os.path.exists(messages_file))
            with open(messages_file, 'r') as f:
                content = f.read()
            self.assertIn(expected_format, content)
            self.assertIn("[FILE]", content)

    def test_mixed_text_and_file_messages_logged(self):
        """Test that both text and file messages are logged correctly."""
        from src.file_logger import log_message
        from src.message_formatter import format_file_message, format_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            # Log a text message
            text_msg = format_message(
                "Alice", datetime(2026, 2, 24, 10, 0, 0), "Hello world"
            )
            log_message(text_msg, messages_file)

            # Log a file message
            file_msg = format_file_message(
                "Bob", datetime(2026, 2, 24, 10, 5, 0), "photo_20260224_100500.jpg", "photo"
            )
            log_message(file_msg, messages_file)

            # Log another text message
            text_msg2 = format_message(
                "Charlie", datetime(2026, 2, 24, 10, 10, 0), "Goodbye"
            )
            log_message(text_msg2, messages_file)

            # Verify all messages are in file in order
            with open(messages_file, 'r') as f:
                lines = f.readlines()

            self.assertEqual(len(lines), 3)
            self.assertIn("Hello world", lines[0])
            self.assertIn("[FILE]", lines[1])
            self.assertIn("photo_20260224_100500.jpg", lines[1])
            self.assertIn("Goodbye", lines[2])


if __name__ == '__main__':
    unittest.main()
