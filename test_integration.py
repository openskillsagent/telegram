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


if __name__ == '__main__':
    unittest.main()
