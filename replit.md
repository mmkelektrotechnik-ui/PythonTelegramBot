# Python Telegram Bot

## Overview
This is a Telegram bot built with Python using the `python-telegram-bot` library (v22.5). The bot runs continuously and responds to commands and messages from Telegram users.

## Current State
- **Status**: Ready to run (requires bot token)
- **Language**: Python 3.11
- **Main Library**: python-telegram-bot v22.5 (async)
- **Architecture**: Event-driven bot with command handlers

## Features
The bot currently supports:
- `/start` - Welcome message with user greeting
- `/help` - List of available commands
- `/about` - Information about the bot
- Echo functionality - Repeats back any text message sent to it

## Setup Instructions

### 1. Create Your Telegram Bot
1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow the prompts to set a name and username for your bot
4. BotFather will give you an API token (looks like: `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`)
5. **Keep this token secret!**

### 2. Add Bot Token to Replit
The bot token should be added as a secret named `TELEGRAM_BOT_TOKEN` in your Replit secrets.

### 3. Run the Bot
Once the token is set, the bot will automatically start running. You can see the console logs to verify it's working.

## Project Structure
```
.
├── bot.py              # Main bot application
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules for Python
└── replit.md          # This file
```

## How to Extend the Bot

### Add a New Command
```python
async def mycommand(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Your command description"""
    await update.message.reply_text('Your response here')

# Register the handler in main()
application.add_handler(CommandHandler("mycommand", mycommand))
```

### Add Inline Keyboards
```python
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Option 1", callback_data='opt1')],
        [InlineKeyboardButton("Option 2", callback_data='opt2')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('Choose:', reply_markup=reply_markup)
```

### Add Conversation Flows
For multi-step conversations, use `ConversationHandler` - see the python-telegram-bot documentation for examples.

## Resources
- [python-telegram-bot Documentation](https://docs.python-telegram-bot.org/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Official Examples](https://github.com/python-telegram-bot/python-telegram-bot/tree/master/examples)

## Recent Changes
- **2025-11-28**: Initial bot setup with basic commands (/start, /help, /about) and echo functionality
