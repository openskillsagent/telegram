"""
Tests for file downloader module.
Tests file extension detection, filename generation, and directory creation.
"""
import os
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import MagicMock


class TestFileDownloader(unittest.TestCase):
    """Tests for file downloader functions."""

    def test_create_downloads_directory(self):
        """Test that downloads directory is created."""
        from src.file_downloader import create_downloads_directory

        with tempfile.TemporaryDirectory() as tmpdir:
            download_dir = os.path.join(tmpdir, "downloads")
            result = create_downloads_directory(download_dir)

            self.assertTrue(os.path.isdir(result))
            self.assertEqual(result, download_dir)

    def test_create_downloads_directory_already_exists(self):
        """Test that function works when directory already exists."""
        from src.file_downloader import create_downloads_directory

        with tempfile.TemporaryDirectory() as tmpdir:
            download_dir = os.path.join(tmpdir, "downloads")
            Path(download_dir).mkdir()

            result = create_downloads_directory(download_dir)

            self.assertTrue(os.path.isdir(result))
            self.assertEqual(result, download_dir)

    def test_get_file_extension_from_file_name(self):
        """Test extension extraction from file object with file_name."""
        from src.file_downloader import get_file_extension

        file_obj = MagicMock()
        file_obj.file_name = "document.pdf"
        file_obj.mime_type = None

        result = get_file_extension(file_obj)
        self.assertEqual(result, "pdf")

    def test_get_file_extension_from_mime_type(self):
        """Test extension extraction from mime_type."""
        from src.file_downloader import get_file_extension

        file_obj = MagicMock()
        file_obj.file_name = None
        file_obj.mime_type = "image/jpeg"

        result = get_file_extension(file_obj)
        self.assertEqual(result, "jpg")

    def test_get_file_extension_multiple_mime_types(self):
        """Test extension extraction for various mime types."""
        from src.file_downloader import get_file_extension

        test_cases = [
            ("image/png", "png"),
            ("application/pdf", "pdf"),
            ("audio/mpeg", "mp3"),
            ("video/mp4", "mp4"),
            ("image/gif", "gif"),
        ]

        for mime_type, expected_ext in test_cases:
            with self.subTest(mime_type=mime_type):
                file_obj = MagicMock()
                file_obj.file_name = None
                file_obj.mime_type = mime_type

                result = get_file_extension(file_obj)
                self.assertEqual(result, expected_ext)

    def test_get_file_extension_unknown_mime_type(self):
        """Test extension extraction with unknown mime type defaults to bin."""
        from src.file_downloader import get_file_extension

        file_obj = MagicMock()
        file_obj.file_name = None
        file_obj.mime_type = "application/unknown"

        result = get_file_extension(file_obj)
        self.assertEqual(result, "bin")

    def test_get_file_extension_none_file_obj(self):
        """Test extension extraction with None file object."""
        from src.file_downloader import get_file_extension

        result = get_file_extension(None)
        self.assertEqual(result, "bin")

    def test_generate_timestamped_filename_basic(self):
        """Test basic timestamped filename generation."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 14, 30, 22)
        result = generate_timestamped_filename("photo", "photo", timestamp)

        self.assertIn("photo_20260224_143022", result)
        self.assertIn(".jpg", result)

    def test_generate_timestamped_filename_with_extension(self):
        """Test filename generation removes existing extension."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 14, 30, 22)
        result = generate_timestamped_filename("photo.jpg", "photo", timestamp)

        self.assertIn("photo_20260224_143022", result)
        self.assertEqual(result.count(".jpg"), 1)

    def test_generate_timestamped_filename_document(self):
        """Test filename generation for document type."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 10, 5, 3)
        result = generate_timestamped_filename("report", "document", timestamp)

        self.assertIn("report_20260224_100503", result)
        self.assertTrue(result.endswith(".bin"))

    def test_generate_timestamped_filename_audio(self):
        """Test filename generation for audio type."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 15, 45, 10)
        result = generate_timestamped_filename("voice", "audio", timestamp)

        self.assertIn("voice_20260224_154510", result)
        self.assertTrue(result.endswith(".mp3"))

    def test_generate_timestamped_filename_video(self):
        """Test filename generation for video type."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 9, 20, 0)
        result = generate_timestamped_filename("clip", "video", timestamp)

        self.assertIn("clip_20260224_092000", result)
        self.assertTrue(result.endswith(".mp4"))

    def test_generate_timestamped_filename_spaces_to_underscores(self):
        """Test that spaces in names are replaced with underscores."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 14, 30, 22)
        result = generate_timestamped_filename("my photo file", "photo", timestamp)

        self.assertIn("my_photo_file_20260224_143022", result)
        self.assertNotIn(" ", result)

    def test_get_file_name_and_type_photo(self):
        """Test extraction of photo file info."""
        from src.file_downloader import get_file_name_and_type

        update = MagicMock()
        update.message.photo = [MagicMock()]
        update.message.document = None
        update.message.audio = None
        update.message.video = None
        update.message.animation = None
        update.message.voice = None
        update.message.video_note = None

        name, file_type = get_file_name_and_type(update)
        self.assertEqual(name, "photo")
        self.assertEqual(file_type, "photo")

    def test_get_file_name_and_type_document(self):
        """Test extraction of document file info."""
        from src.file_downloader import get_file_name_and_type

        update = MagicMock()
        update.message.photo = None
        update.message.document = MagicMock(file_name="report.pdf")
        update.message.audio = None
        update.message.video = None
        update.message.animation = None
        update.message.voice = None
        update.message.video_note = None

        name, file_type = get_file_name_and_type(update)
        self.assertEqual(name, "report.pdf")
        self.assertEqual(file_type, "document")

    def test_get_file_name_and_type_audio(self):
        """Test extraction of audio file info."""
        from src.file_downloader import get_file_name_and_type

        update = MagicMock()
        update.message.photo = None
        update.message.document = None
        update.message.audio = MagicMock(file_name="song.mp3")
        update.message.video = None
        update.message.animation = None
        update.message.voice = None
        update.message.video_note = None

        name, file_type = get_file_name_and_type(update)
        self.assertEqual(name, "song.mp3")
        self.assertEqual(file_type, "audio")

    def test_get_file_name_and_type_video(self):
        """Test extraction of video file info."""
        from src.file_downloader import get_file_name_and_type

        update = MagicMock()
        update.message.photo = None
        update.message.document = None
        update.message.audio = None
        update.message.video = MagicMock(file_name="movie.mp4")
        update.message.animation = None
        update.message.voice = None
        update.message.video_note = None

        name, file_type = get_file_name_and_type(update)
        self.assertEqual(name, "movie.mp4")
        self.assertEqual(file_type, "video")

    def test_get_file_name_and_type_voice(self):
        """Test extraction of voice message info."""
        from src.file_downloader import get_file_name_and_type

        update = MagicMock()
        update.message.photo = None
        update.message.document = None
        update.message.audio = None
        update.message.video = None
        update.message.animation = None
        update.message.voice = MagicMock()
        update.message.video_note = None

        name, file_type = get_file_name_and_type(update)
        self.assertEqual(name, "voice")
        self.assertEqual(file_type, "voice")

    def test_generate_timestamped_filename_preserves_zip_extension(self):
        """Test that .zip extension is preserved from original filename."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 14, 30, 22)
        result = generate_timestamped_filename("archive.zip", "document", timestamp)

        self.assertIn("archive_20260224_143022", result)
        self.assertTrue(result.endswith(".zip"))
        self.assertNotIn(".bin", result)

    def test_generate_timestamped_filename_preserves_pdf_extension(self):
        """Test that .pdf extension is preserved from original filename."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 10, 5, 3)
        result = generate_timestamped_filename("report.pdf", "document", timestamp)

        self.assertIn("report_20260224_100503", result)
        self.assertTrue(result.endswith(".pdf"))

    def test_generate_timestamped_filename_preserves_xlsx_extension(self):
        """Test that .xlsx extension is preserved from original filename."""
        from src.file_downloader import generate_timestamped_filename

        timestamp = datetime(2026, 2, 24, 15, 45, 10)
        result = generate_timestamped_filename("spreadsheet.xlsx", "document", timestamp)

        self.assertIn("spreadsheet_20260224_154510", result)
        self.assertTrue(result.endswith(".xlsx"))

    def test_generate_timestamped_filename_preserves_custom_extensions(self):
        """Test that various custom extensions are preserved."""
        from src.file_downloader import generate_timestamped_filename

        test_cases = [
            ("data.json", "document", ".json"),
            ("script.py", "document", ".py"),
            ("config.yaml", "document", ".yaml"),
            ("image.bmp", "document", ".bmp"),
            ("archive.tar.gz", "document", ".gz"),  # Gets last extension
        ]

        timestamp = datetime(2026, 2, 24, 12, 0, 0)

        for filename, file_type, expected_ext in test_cases:
            with self.subTest(filename=filename):
                result = generate_timestamped_filename(filename, file_type, timestamp)
                self.assertTrue(result.endswith(expected_ext), f"Expected {expected_ext}, got {result}")


if __name__ == "__main__":
    unittest.main()
