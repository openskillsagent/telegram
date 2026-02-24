"""
Unit tests for message formatter.
Tests formatting messages as: sender - timestamp - text
"""
import unittest
from datetime import datetime


class TestMessageFormatter(unittest.TestCase):
    """Test message formatting functionality."""

    def test_format_message_basic(self):
        """Test basic message formatting: sender - timestamp - text."""
        from src.message_formatter import format_message

        sender = "john_doe"
        timestamp = datetime(2026, 2, 24, 10, 30, 45)
        text = "Hello, this is a test message"

        result = format_message(sender, timestamp, text)

        expected = "john_doe - 2026-02-24 10:30:45 - Hello, this is a test message"
        self.assertEqual(result, expected)

    def test_format_message_with_special_characters(self):
        """Test message formatting with special characters in text."""
        from src.message_formatter import format_message

        sender = "user123"
        timestamp = datetime(2026, 2, 24, 15, 45, 30)
        text = "Test with special chars: @#$%&*()"

        result = format_message(sender, timestamp, text)

        expected = "user123 - 2026-02-24 15:45:30 - Test with special chars: @#$%&*()"
        self.assertEqual(result, expected)

    def test_format_message_with_multiline_text(self):
        """Test message formatting with multiline text (should be preserved)."""
        from src.message_formatter import format_message

        sender = "alice"
        timestamp = datetime(2026, 1, 15, 8, 0, 0)
        text = "Line 1\nLine 2\nLine 3"

        result = format_message(sender, timestamp, text)

        expected = "alice - 2026-01-15 08:00:00 - Line 1\nLine 2\nLine 3"
        self.assertEqual(result, expected)

    def test_format_message_timestamp_format(self):
        """Test that timestamp is formatted as YYYY-MM-DD HH:MM:SS."""
        from src.message_formatter import format_message

        sender = "bot_test"
        timestamp = datetime(2026, 12, 31, 23, 59, 59)
        text = "New Year's Eve message"

        result = format_message(sender, timestamp, text)

        # Verify timestamp portion is correct
        self.assertIn("2026-12-31 23:59:59", result)
        self.assertTrue(result.startswith("bot_test - 2026-12-31 23:59:59"))

    def test_format_message_empty_text(self):
        """Test message formatting with empty text."""
        from src.message_formatter import format_message

        sender = "user"
        timestamp = datetime(2026, 2, 24, 12, 0, 0)
        text = ""

        result = format_message(sender, timestamp, text)

        expected = "user - 2026-02-24 12:00:00 - "
        self.assertEqual(result, expected)

    def test_format_file_message_basic(self):
        """Test basic file message formatting."""
        from src.message_formatter import format_file_message

        sender = "john_doe"
        timestamp = datetime(2026, 2, 24, 10, 30, 45)
        file_name = "photo_20260224_103045.jpg"
        file_type = "photo"

        result = format_file_message(sender, timestamp, file_name, file_type)

        expected = "john_doe - 2026-02-24 10:30:45 - [FILE] photo: photo_20260224_103045.jpg"
        self.assertEqual(result, expected)

    def test_format_file_message_document(self):
        """Test file message formatting for documents."""
        from src.message_formatter import format_file_message

        sender = "alice"
        timestamp = datetime(2026, 2, 24, 14, 15, 30)
        file_name = "report_20260224_141530.pdf"
        file_type = "document"

        result = format_file_message(sender, timestamp, file_name, file_type)

        expected = "alice - 2026-02-24 14:15:30 - [FILE] document: report_20260224_141530.pdf"
        self.assertEqual(result, expected)

    def test_format_file_message_audio(self):
        """Test file message formatting for audio."""
        from src.message_formatter import format_file_message

        sender = "bob"
        timestamp = datetime(2026, 2, 24, 9, 0, 15)
        file_name = "voice_20260224_090015.ogg"
        file_type = "audio"

        result = format_file_message(sender, timestamp, file_name, file_type)

        expected = "bob - 2026-02-24 09:00:15 - [FILE] audio: voice_20260224_090015.ogg"
        self.assertEqual(result, expected)

    def test_format_file_message_video(self):
        """Test file message formatting for video."""
        from src.message_formatter import format_file_message

        sender = "video_user"
        timestamp = datetime(2026, 2, 24, 20, 45, 0)
        file_name = "clip_20260224_204500.mp4"
        file_type = "video"

        result = format_file_message(sender, timestamp, file_name, file_type)

        expected = "video_user - 2026-02-24 20:45:00 - [FILE] video: clip_20260224_204500.mp4"
        self.assertEqual(result, expected)

    def test_format_file_message_timestamp_format(self):
        """Test that timestamp in file message is formatted as YYYY-MM-DD HH:MM:SS."""
        from src.message_formatter import format_file_message

        sender = "test_user"
        timestamp = datetime(2026, 12, 31, 23, 59, 59)
        file_name = "doc_20261231_235959.pdf"
        file_type = "document"

        result = format_file_message(sender, timestamp, file_name, file_type)

        # Verify timestamp portion is correct
        self.assertIn("2026-12-31 23:59:59", result)
        self.assertTrue(result.startswith("test_user - 2026-12-31 23:59:59"))

    def test_format_file_message_contains_file_marker(self):
        """Test that file message contains [FILE] marker."""
        from src.message_formatter import format_file_message

        sender = "sender"
        timestamp = datetime(2026, 2, 24, 12, 0, 0)
        file_name = "file.pdf"
        file_type = "document"

        result = format_file_message(sender, timestamp, file_name, file_type)

        self.assertIn("[FILE]", result)
        self.assertIn("document:", result)


if __name__ == '__main__':
    unittest.main()
