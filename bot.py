import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from handlers import (
    start, help_command, newproject, projects_command, stats_command,
    catalog_command, material_command, costs_command, budget_command,
    timeline_command, team_command, vacations_command, report_command,
    handle_message, handle_voice
)

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Bot Token aus Environment Variables
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

def main():
    """Bot Application erstellen und Handler registrieren"""
    application = Application.builder().token(TOKEN).build()

    # Command Handlers
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('hilfe', help_command))
    application.add_handler(CommandHandler('neusprojekt', newproject))
    application.add_handler(CommandHandler('projekte', projects_command))
    application.add_handler(CommandHandler('statistiken', stats_command))
    application.add_handler(CommandHandler('katalog', catalog_command))
    application.add_handler(CommandHandler('material', material_command))
    application.add_handler(CommandHandler('kosten', costs_command))
    application.add_handler(CommandHandler('budget', budget_command))
    application.add_handler(CommandHandler('zeitplan', timeline_command))
    application.add_handler(CommandHandler('team', team_command))
    application.add_handler(CommandHandler('urlaub', vacations_command))
    application.add_handler(CommandHandler('bericht', report_command))
    
    # Message Handlers
    application.add_handler(MessageHandler(filters.VOICE, handle_voice))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Bot starten
    logger.info('🤖 Bot gestartet!')
    application.run_polling()

if __name__ == '__main__':
    main()
