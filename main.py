#!/usr/bin/env python3
"""
Telegram Bot Message Receiver
Standalone Python app that connects to Telegram bot and logs all direct messages.
"""
import asyncio
import logging
import sys
from pathlib import Path

from src.bot_handler import run_bot
from src.env_loader import load_bot_name, load_bot_token

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main() -> None:
    """Main entry point for the bot."""
    env_file = Path(".env")

    # Load bot configuration from .env
    try:
        logger.info(f"Loading configuration from {env_file}")
        token = load_bot_token(str(env_file))
        bot_name = load_bot_name(str(env_file))
        logger.info(f"Configuration loaded successfully (bot: @{bot_name})")
    except FileNotFoundError:
        print(f"Error: {env_file} file not found", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    # Run the bot
    logger.info(f"Starting Telegram bot receiver (@{bot_name})...")
    try:
        asyncio.run(run_bot(token, "MESSAGES.txt"))
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
