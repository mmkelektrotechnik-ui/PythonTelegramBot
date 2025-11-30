import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Bot Token aus Environment Variables
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Hallo! Ich kann Sprachnachrichten verarbeiten 🎤')

async def voice_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        logger.info('🎤 Sprachnachricht empfangen...')

        # Schritt 1: Bestätigung senden
        await update.message.reply_text('🔊 Sprachnachricht empfangen - verarbeite...')

        # Schritt 2: Hier würde echte Spracherkennung kommen
        # FÜR TEST: Simuliere einfach die Erkennung
        simulated_text = "heute Baustelle - 2 Personen jeweils 8 Stunden"

        # Schritt 3: Ergebnis senden
        await update.message.reply_text(f'📝 Erkannt: "{simulated_text}"')

        # Schritt 4: Bestätigung
        await update.message.reply_text('✅ Fertig verarbeitet!')

    except Exception as e:
        logger.error(f'Fehler bei Sprachnachricht: {e}')
        await update.message.reply_text('❌ Fehler beim Verarbeiten')

async def text_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f'Du sagtest: {text}')

def main():
    # Bot Application erstellen
    application = Application.builder().token(TOKEN).build()

    # Handler registrieren
    application.add_handler(CommandHandler('start', start_command))
    application.add_handler(MessageHandler(filters.VOICE, voice_message_handler))
    application.add_handler(MessageHandler(filters.TEXT, text_message_handler))

    # Bot starten
    logger.info('🤖 Bot gestartet!')
    application.run_polling()

if __name__ == '__main__':
    main()