# Quick Start Guide

## 5-Minute Setup

### 1. Setup Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install python-telegram-bot --upgrade
```

### 3. Add Your Bot Token and Name
```bash
echo "PRIVATE_BOT_NAME=YOUR_BOT_NAME_HERE" > .env
echo "PRIVATE_BOT_TOKEN=YOUR_TOKEN_HERE" >> .env
```

Replace:
- `YOUR_BOT_NAME_HERE` with your bot's username
- `YOUR_TOKEN_HERE` with your actual bot token from [@BotFather](https://t.me/botfather)

### 4. Run Tests (Optional)
```bash
python3 -m unittest discover -s . -p "test_*.py" -v
```

All 30 tests should pass ✅

### 5. Start the Bot
```bash
python3 main.py
```

## That's It! 🎉

Now:
1. Open Telegram
2. Send a direct message to your bot ([YOUR_BOT_NAME_HERE](https://t.me/YOUR_BOT_NAME_HERE))
3. Watch it appear on console
4. Check `MESSAGES.txt` - message will be there too!

## Example Message Format

When you send a message to your bot, it will be logged as:

```
Your Name - 2026-02-24 10:30:45 - Your message here
```

And this will appear both:
- **On console** (instantly)
- **In MESSAGES.txt** (appended)

## Configuration (.env Format)

Your `.env` file should contain:
```
PRIVATE_BOT_NAME=your_bot_username
PRIVATE_BOT_TOKEN=your_bot_token
```

## Stopping the Bot

Press `Ctrl+C` in the terminal.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: telegram` | Run `pip install python-telegram-bot --upgrade` |
| `PRIVATE_BOT_TOKEN not found` | Check .env file has correct token |
| Bot not responding | Make sure you sent a direct message, not group |
| Permission error | Check write permissions in project folder |

## Test Commands

```bash
# Run all tests
python3 -m unittest discover -s . -p "test_*.py" -v

# Run specific test file
python3 -m unittest test_env_loader.py -v

# Run specific test
python3 -m unittest test_message_formatter.TestMessageFormatter.test_format_message_basic -v
```

## What Gets Logged?

**MESSAGES.txt contains:**
- Sender name (or username if name unavailable, or ID as last resort)
- Timestamp in format: YYYY-MM-DD HH:MM:SS
- Full message text (including newlines and special chars)

**Console output:** Same format as MESSAGES.txt

**Example MESSAGES.txt:**
```
Alice Smith - 2026-02-24 10:30:45 - Hello bot!
Bob Johnson - 2026-02-24 10:32:10 - How are you?
Charlie Brown - 2026-02-24 10:35:22 - Testing 123
```

## File Structure

```
telegram/
├── main.py                    ← Run this!
├── .env                       ← Put token here
├── MESSAGES.txt              ← Messages logged here
└── src/
    ├── env_loader.py         ← Load token
    ├── message_formatter.py   ← Format messages
    ├── file_logger.py        ← Log to file
    ├── message_handler.py    ← Handle messages
    └── bot_handler.py        ← Telegram connection
```

## Need More Info?

See [README.md](README.md) for full documentation.
