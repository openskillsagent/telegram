"""
Unit tests for environment variable loader.
Tests loading PRIVATE_BOT_TOKEN and PRIVATE_BOT_NAME from .env file.
"""
import os
import tempfile
import unittest
from pathlib import Path


class TestEnvLoader(unittest.TestCase):
    """Test environment variable loading functionality."""

    def test_load_private_bot_token_from_env_file(self):
        """Test loading PRIVATE_BOT_TOKEN from .env file."""
        from src.env_loader import load_bot_token

        # Create temporary .env file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.env', delete=False) as f:
            f.write('PRIVATE_BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11\n')
            env_file = f.name

        try:
            token = load_bot_token(env_file)
            self.assertEqual(token, '123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11')
        finally:
            os.unlink(env_file)

    def test_load_private_bot_name_from_env_file(self):
        """Test loading PRIVATE_BOT_NAME from .env file."""
        from src.env_loader import load_bot_name

        # Create temporary .env file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.env', delete=False) as f:
            f.write('PRIVATE_BOT_NAME=my_test_bot\n')
            env_file = f.name

        try:
            name = load_bot_name(env_file)
            self.assertEqual(name, 'my_test_bot')
        finally:
            os.unlink(env_file)

    def test_token_not_found_raises_error(self):
        """Test that missing PRIVATE_BOT_TOKEN raises ValueError."""
        from src.env_loader import load_bot_token

        with tempfile.NamedTemporaryFile(mode='w', suffix='.env', delete=False) as f:
            f.write('OTHER_VAR=value\n')
            env_file = f.name

        try:
            with self.assertRaises(ValueError) as context:
                load_bot_token(env_file)
            self.assertIn('PRIVATE_BOT_TOKEN', str(context.exception))
        finally:
            os.unlink(env_file)

    def test_bot_name_not_found_raises_error(self):
        """Test that missing PRIVATE_BOT_NAME raises ValueError."""
        from src.env_loader import load_bot_name

        with tempfile.NamedTemporaryFile(mode='w', suffix='.env', delete=False) as f:
            f.write('OTHER_VAR=value\n')
            env_file = f.name

        try:
            with self.assertRaises(ValueError) as context:
                load_bot_name(env_file)
            self.assertIn('PRIVATE_BOT_NAME', str(context.exception))
        finally:
            os.unlink(env_file)

    def test_env_file_not_found_raises_error(self):
        """Test that missing .env file raises FileNotFoundError."""
        from src.env_loader import load_bot_token

        with self.assertRaises(FileNotFoundError):
            load_bot_token('/nonexistent/.env')

    def test_token_with_whitespace_is_stripped(self):
        """Test that token whitespace is stripped."""
        from src.env_loader import load_bot_token

        with tempfile.NamedTemporaryFile(mode='w', suffix='.env', delete=False) as f:
            f.write('PRIVATE_BOT_TOKEN=  123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11  \n')
            env_file = f.name

        try:
            token = load_bot_token(env_file)
            self.assertEqual(token, '123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11')
        finally:
            os.unlink(env_file)

    def test_bot_name_with_whitespace_is_stripped(self):
        """Test that bot name whitespace is stripped."""
        from src.env_loader import load_bot_name

        with tempfile.NamedTemporaryFile(mode='w', suffix='.env', delete=False) as f:
            f.write('PRIVATE_BOT_NAME=  test_bot_name  \n')
            env_file = f.name

        try:
            name = load_bot_name(env_file)
            self.assertEqual(name, 'test_bot_name')
        finally:
            os.unlink(env_file)


if __name__ == '__main__':
    unittest.main()
