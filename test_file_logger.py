"""
Unit tests for file logger.
Tests appending formatted messages to MESSAGES.txt file.
"""
import os
import tempfile
import unittest
from datetime import datetime


class TestFileLogger(unittest.TestCase):
    """Test file logging functionality."""

    def test_log_message_creates_file_if_not_exists(self):
        """Test that log_message creates MESSAGES.txt if it doesn't exist."""
        from src.file_logger import log_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')
            message = "user1 - 2026-02-24 10:30:00 - Test message"

            log_message(message, messages_file)

            self.assertTrue(os.path.exists(messages_file))

    def test_log_message_appends_to_file(self):
        """Test that log_message appends to existing file."""
        from src.file_logger import log_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            # Log first message
            message1 = "user1 - 2026-02-24 10:30:00 - First message"
            log_message(message1, messages_file)

            # Log second message
            message2 = "user2 - 2026-02-24 10:35:00 - Second message"
            log_message(message2, messages_file)

            # Read and verify both messages are in file
            with open(messages_file, 'r') as f:
                content = f.read()

            self.assertIn(message1, content)
            self.assertIn(message2, content)

    def test_log_message_adds_newline(self):
        """Test that each message ends with a newline."""
        from src.file_logger import log_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            message = "sender - 2026-02-24 12:00:00 - Message text"
            log_message(message, messages_file)

            with open(messages_file, 'r') as f:
                content = f.read()

            # Check that content ends with newline
            self.assertTrue(content.endswith('\n'))

    def test_log_multiple_messages_preserve_order(self):
        """Test that multiple messages are logged in order."""
        from src.file_logger import log_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            messages = [
                "alice - 2026-02-24 10:00:00 - Message 1",
                "bob - 2026-02-24 10:05:00 - Message 2",
                "charlie - 2026-02-24 10:10:00 - Message 3",
            ]

            for msg in messages:
                log_message(msg, messages_file)

            with open(messages_file, 'r') as f:
                lines = f.readlines()

            # Verify all messages are present and in correct order
            self.assertEqual(len(lines), 3)
            self.assertEqual(lines[0].strip(), messages[0])
            self.assertEqual(lines[1].strip(), messages[1])
            self.assertEqual(lines[2].strip(), messages[2])

    def test_log_message_with_newlines_in_text(self):
        """Test logging message that contains newlines."""
        from src.file_logger import log_message

        with tempfile.TemporaryDirectory() as tmpdir:
            messages_file = os.path.join(tmpdir, 'MESSAGES.txt')

            message = "user - 2026-02-24 12:00:00 - Line 1\nLine 2\nLine 3"
            log_message(message, messages_file)

            with open(messages_file, 'r') as f:
                content = f.read()

            self.assertIn(message, content)


if __name__ == '__main__':
    unittest.main()
