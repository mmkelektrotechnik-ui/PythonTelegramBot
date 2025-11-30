import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder, CommandHandler, MessageHandler, 
    filters, ContextTypes, ConversationHandler
)
from handlers import (
    start, help_command, newproject, projects_command, 
    stats_command, handle_message, handle_voice
)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    """Starte den Bot"""
    TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')
    
    if not TOKEN:
        print("❌ TELEGRAM_BOT_TOKEN nicht gesetzt!")
        return
    
    print("🔴 HANDWERKER-BOT STARTET...")
    
    # Erstelle Application
    application = ApplicationBuilder().token(TOKEN).build()
    
    # Command Handler
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("newproject", newproject))
    application.add_handler(CommandHandler("projects", projects_command))
    application.add_handler(CommandHandler("stats", stats_command))
    
    # Message Handler (Text)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Voice Handler
    application.add_handler(MessageHandler(filters.VOICE, handle_voice))
    
    print("🟢 BOT IST ONLINE!")
    print("Die folgenden Commands sind aktiv:")
    print("  /start - Willkommen")
    print("  /help - Hilfe")
    print("  /newproject - Neues Projekt")
    print("  /projects - Alle Projekte")
    print("  /stats - Statistiken")
    print("  🎤 Sprachnachrichten werden automatisch verarbeitet!")
    
    # Starte Polling
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
