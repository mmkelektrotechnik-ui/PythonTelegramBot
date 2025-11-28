import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responds to /start command"""
    user = update.effective_user
    await update.message.reply_text(
        f'Hello {user.first_name}! 👋\n\n'
        f'I am your Telegram bot. Type /help to see available commands.'
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responds to /help command"""
    help_text = """
Available commands:
/start - Start the bot and get a welcome message
/help - Show this help message
/about - Learn more about this bot

You can also send me any text message and I'll echo it back to you!
    """
    await update.message.reply_text(help_text)


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responds to /about command"""
    await update.message.reply_text(
        'This is a Python Telegram Bot built with python-telegram-bot library.\n'
        'Version: 1.0\n'
        'Made with ❤️ on Replit'
    )


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Echo user messages"""
    await update.message.reply_text(f'You said: {update.message.text}')


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors caused by updates"""
    logger.error(f'Update {update} caused error {context.error}')


def main():
    """Start the bot"""
    token = os.environ.get('TELEGRAM_BOT_TOKEN')
    
    if not token:
        logger.error('TELEGRAM_BOT_TOKEN not found in environment variables!')
        print('ERROR: Please set TELEGRAM_BOT_TOKEN in your secrets.')
        print('Get your token from @BotFather on Telegram.')
        return
    
    application = (
        Application.builder()
        .token(token)
        .concurrent_updates(True)
        .read_timeout(30)
        .write_timeout(30)
        .build()
    )
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    
    application.add_error_handler(error_handler)
    
    logger.info('Bot started successfully! Press Ctrl+C to stop.')
    print('🤖 Bot is running...')
    print('Press Ctrl+C to stop the bot')
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
