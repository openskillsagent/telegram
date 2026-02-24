"""
Telegram bot connection handler.
Manages bot connection, message reception, and error handling.
"""
import asyncio
import logging
import sys
from typing import Callable

from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters

from .env_loader import load_bot_token
from .file_logger import log_message
from .message_formatter import format_message
from .message_handler import (
    extract_message_text,
    extract_message_timestamp,
    extract_sender,
    is_direct_message,
)

logger = logging.getLogger(__name__)


class TelegramBotReceiver:
    """Handles Telegram bot message reception."""

    def __init__(self, token: str, messages_file: str = "MESSAGES.txt"):
        """
        Initialize the bot receiver.

        Args:
            token: Telegram bot token
            messages_file: Path to messages log file
        """
        self.token = token
        self.messages_file = messages_file
        self.app = None

    async def handle_direct_message(
        self, update: Update, context: ContextTypes.DEFAULT_TYPE
    ) -> None:
        """
        Handle incoming direct messages.

        Args:
            update: Telegram update object
            context: Telegram context object
        """
        if not is_direct_message(update):
            return

        try:
            sender = extract_sender(update)
            timestamp = extract_message_timestamp(update)
            text = extract_message_text(update)

            # Format and log message
            formatted_msg = format_message(sender, timestamp, text)
            log_message(formatted_msg, self.messages_file)

            # Print to console
            print(formatted_msg)

        except Exception as e:
            logger.error(f"Error handling message: {e}")

    async def start(self) -> None:
        """
        Start the bot and keep it running.

        Raises:
            Exception: If connection fails
        """
        try:
            self.app = Application.builder().token(self.token).build()

            # Add message handler for direct messages
            self.app.add_handler(
                MessageHandler(filters.TEXT & (~filters.COMMAND), self.handle_direct_message)
            )

            logger.info("Starting bot...")
            await self.app.initialize()
            await self.app.start()
            await self.app.updater.start_polling()

            logger.info("Bot started and listening for messages...")

            # Keep the bot running
            await asyncio.Event().wait()

        except Exception as e:
            logger.error(f"Bot connection error: {e}")
            print(f"Error: Failed to connect to Telegram server: {e}", file=sys.stderr)
            sys.exit(1)

    async def stop(self) -> None:
        """Stop the bot gracefully."""
        if self.app:
            await self.app.updater.stop()
            await self.app.stop()
            await self.app.shutdown()


async def run_bot(token: str, messages_file: str = "MESSAGES.txt") -> None:
    """
    Run the Telegram bot receiver.

    Args:
        token: Telegram bot token
        messages_file: Path to messages log file
    """
    receiver = TelegramBotReceiver(token, messages_file)

    try:
        await receiver.start()
    except KeyboardInterrupt:
        logger.info("Shutting down...")
        await receiver.stop()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)
