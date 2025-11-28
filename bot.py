import os
import requests
import json
import re
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import speech_recognition as sr
from pydub import AudioSegment
import tempfile
from datetime import datetime

# Einfache Konfiguration
TELEGRAM_TOKEN = os.environ['TELEGRAM_BOT_TOKEN']

# Einfache lokale Speicherung
class SimpleStorage:
    def __init__(self):
        self.data_file = "handwerker_daten.json"
        self.load_data()

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
        else:
            self.data = {"baustellen": {}}

    def save_data(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def add_arbeit(self, projekt, text, material=None, stunden=None):
        if projekt not in self.data["baustellen"]:
            self.data["baustellen"][projekt] = []

        eintrag = {
            "datum": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "text": text,
            "material": material,
            "stunden": stunden or 0
        }

        self.data["baustellen"][projekt].append(eintrag)
        self.save_data()
        return True

# Einfache Spracherkennung
def erkenne_handwerker_text(text):
    projekt = "Allgemeine Baustelle"
    if "projekt" in text.lower():
        teile = text.split("projekt")
        if len(teile) > 1:
            projekt = teile[1].strip()

    material = None
    if any(wort in text.lower() for wort in ['kabel', 'leitung']):
        material = "Kabel/Leitungen"
    elif 'steckdose' in text.lower():
        material = "Steckdosen"
    elif 'schalter' in text.lower():
        material = "Schalter"
    elif 'fliese' in text.lower():
        material = "Fliesen"

    stunden = 8
    if 'stunde' in text.lower():
        try:
            stunden = int(text.split("stunde")[0].split(" ")[-1])
        except:
            pass

    return {
        "projekt": projekt,
        "material": material,
        "stunden": stunden,
        "text": text
    }

# Telegram Bot
storage = SimpleStorage()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛠️ **HANDWERKER-SPRACHBOT** ✅\n\n"
        "Sprich einfach deine Berichte!\n"
        "Beispiele:\n"
        "• 'Projekt Müller Haus - 5 Meter Kabel verlegt'\n"  
        "• '2 Steckdosen getauscht, 3 Stunden gearbeitet'\n"
        "• 'Baustelle Meier - Fliesen verlegt'\n\n"
        "Alles wird automatisch gespeichert! 🎯"
    )

# HIER WAR DER FEHLER - es fehlte "def"
async def handle_voice_simple(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        await update.message.reply_text("🔄 Verarbeite Sprachnachricht...")

        # Sprachdatei verarbeiten
        voice_file = await update.message.voice.get_file()

        with tempfile.NamedTemporaryFile(delete=False, suffix='.ogg') as ogg_file:
            await voice_file.download_to_drive(ogg_file.name)

            audio = AudioSegment.from_ogg(ogg_file.name)
            wav_file = ogg_file.name.replace('.ogg', '.wav')
            audio.export(wav_file, format='wav')

            r = sr.Recognizer()
            with sr.AudioFile(wav_file) as source:
                audio_data = r.record(source)
                text = r.recognize_google(audio_data, language='de-DE')

            await update.message.reply_text(f"🎤 **Erkannt:** {text}")

            # Einfache Verarbeitung
            daten = erkenne_handwerker_text(text)

            # Speichern
            storage.add_arbeit(
                daten["projekt"], 
                daten["text"],
                daten["material"],
                daten["stunden"]
            )

            # Erfolgsmeldung
            await update.message.reply_text(
                f"✅ **GESPEICHERT!**\n\n"
                f"**Projekt:** {daten['projekt']}\n"
                f"**Material:** {daten['material'] or 'Various'}\n" 
                f"**Stunden:** {daten['stunden']}h\n\n"
                f"📊 **Alle Daten sicher gespeichert!**"
            )

            # Aufräumen
            os.unlink(ogg_file.name)
            os.unlink(wav_file)

    except Exception as e:
        await update.message.reply_text(f"❌ Fehler: {str(e)}")

# Bot starten
app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.VOICE, handle_voice_simple))

print("🤖 EINFACHER HANDWERKER-BOT LÄUFT...")
app.run_polling()