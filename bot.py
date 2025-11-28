import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import speech_recognition as sr
from pydub import AudioSegment
import tempfile

# Logging setup
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responds to /start command"""
    user = update.effective_user
    await update.message.reply_text(
        f'Hallo {user.first_name}!\n\n'
        f'Ich bin dein Sprach-Bot. Type /help für Befehle.'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responds to /help command"""
    help_text = (
        "Verfügbare Befehle:\n"
        "/start - Starte den Bot\n"
        "/help - Zeige diese Hilfe\n"
        "/about - Informationen über den Bot\n\n"
        "Du kannst mir auch Textnachrichten oder SPRACHNACHRICHTEN schicken!"
    )
    await update.message.reply_text(help_text)

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responds to /about command"""
    await update.message.reply_text(
        'Dies ist ein Python Telegram Bot mit Spracherkennung.\n'
        'Version: 2.0\n'
        'Made with ❤️ on Replit'
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Echo user messages"""
    await update.message.reply_text(f'Du sagtest: {update.message.text}')

# NEU: Spracherkennung für Sprachnachrichten
async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle voice messages"""
    try:
        await update.message.reply_text("🔄 Verarbeite Sprachnachricht...")

        # Sprachdatei herunterladen
        voice_file = await update.message.voice.get_file()

        # Temporäre Dateien erstellen
        with tempfile.NamedTemporaryFile(delete=False, suffix='.ogg') as ogg_file:
            await voice_file.download_to_drive(ogg_file.name)

            # OGG zu WAV konvertieren
            audio = AudioSegment.from_ogg(ogg_file.name)
            wav_file = ogg_file.name.replace('.ogg', '.wav')
            audio.export(wav_file, format='wav')

            # Spracherkennung
            r = sr.Recognizer()
            with sr.AudioFile(wav_file) as source:
                audio_data = r.record(source)
                text = r.recognize_google(audio_data, language='de-DE')

            # Antwort mit erkanntem Text
            await update.message.reply_text(f'🎤 **Erkannter Text:**\n{text}')

            # Aufräumen
            os.unlink(ogg_file.name)
            os.unlink(wav_file)

    except sr.UnknownValueError:
        await update.message.reply_text("❌ Konnte die Sprache nicht verstehen.")
    except sr.RequestError as e:
        await update.message.reply_text(f"❌ Fehler bei der Spracherkennung: {e}")
    except Exception as e:
        await update.message.reply_text(f"❌ Unerwarteter Fehler: {str(e)}")

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors caused by updates"""
    logger.error(f'Update {update} caused error {context.error}')

def main():
    """Start the bot"""
    token = os.environ.get('TELEGRAM_BOT_TOKEN')
    if not token:
        logger.error('TELEGRAM_BOT_TOKEN not found in environment variables!')
        print('ERROR: Bitte setze TELEGRAM_BOT_TOKEN in deinen Secrets.')
        print('Hole dir deinen Token von @BotFather auf Telegram.')
        return

    # Bot application erstellen
    application = (
        ApplicationBuilder()
        .token(token)
        .concurrent_updates(True)
        .read_timeout(30)
        .write_timeout(30)
        .build()
    )

    # Handler registrieren
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    application.add_handler(MessageHandler(filters.VOICE, handle_voice))  # NEU: Voice Handler
    application.add_error_handler(error_handler)

    logger.info('Bot started successfully! Press Ctrl+C to stop...')
    print('🤖 Bot mit Spracherkennung läuft...')
    print('Drücke Ctrl+C um den Bot zu stoppen')

    application.run_polling()

if __name__ == '__main__':
    main()