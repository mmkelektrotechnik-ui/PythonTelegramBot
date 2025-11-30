from telegram import Update
from telegram.ext import ContextTypes
import speech_recognition as sr
from pydub import AudioSegment
import tempfile
import os
from storage import HandwerkerStorage

storage = HandwerkerStorage()

# COMMAND HANDLER
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start command"""
    text = """
🛠️ **HANDWERKER-BOT v1.0** ✅

Willkommen! Ich bin dein digitaler Handwerker-Assistent.

**Verfügbare Commands:**
/help - Zeige alle Commands
/newproject - Neues Projekt erstellen
/projects - Alle Projekte anzeigen
/log - Arbeit protokollieren (mit Text)
/stats - Statistiken anzeigen
/material - Material hinzufügen
/costs - Kosten berechnen
/export - Daten exportieren

💡 Tipp: Schreib einfach eine Sprachnachricht!
"""
    await update.message.reply_text(text)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Help command"""
    text = """
📖 **HILFE - Commands Erklärt:**

**Projekte verwalten:**
/newproject - Neues Projekt (folge den Schritten)
/projects - Zeige alle aktiven Projekte
/editproject - Projekt bearbeiten

**Arbeiten dokumentieren:**
/log - Text-basierte Arbeitseingabe
🎤 Sprachnachricht - Automatisch erkannt!

**Materialien:**
/material - Material zu Projekt hinzufügen
/materials [Projekt-Nr] - Zeige Materialien

**Berichte:**
/stats - Arbeitsstatistiken
/costs [Projekt-Nr] - Kosten berechnen
/report - Detailbericht erstellen
/export - Als JSON exportieren

**Beispiele:**
"Projekt 1: 5 Meter Kabel verlegt, 4 Stunden"
"Neue Steckdosen installiert"
"Material: 10x Fliesen, 50€"
"""
    await update.message.reply_text(text)

async def newproject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Neues Projekt erstellen"""
    user_id = update.effective_user.id
    
    # Speichere State für Multi-Step Dialog
    context.user_data['creating_project'] = True
    context.user_data['user_id'] = user_id
    
    await update.message.reply_text(
        "📝 **Neues Projekt erstellen**\n\n"
        "Wie heißt das Projekt?"
    )

async def projects_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Zeige alle Projekte"""
    projekte = storage.get_projekte()
    
    if not projekte:
        await update.message.reply_text("❌ Keine Projekte vorhanden.\nErstelle eines mit /newproject")
        return
    
    text = "📋 **ALLE PROJEKTE:**\n\n"
    for pid, p in projekte.items():
        text += f"#{pid} - {p['name']}\n"
        text += f"   Kunde: {p.get('kunde', 'Keine Angabe')}\n"
        text += f"   Stunden: {p['stunden']}h | Kosten: {p['kosten']}€\n"
        text += f"   Status: {p['status']}\n\n"
    
    await update.message.reply_text(text)

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Zeige Statistiken"""
    stats = storage.get_statistiken()
    
    text = "📊 **STATISTIKEN:**\n\n"
    text += f"🏗️ Anzahl Projekte: {stats['anzahl_projekte']}\n"
    text += f"⏱️ Gesamtstunden: {stats['total_stunden']}h\n"
    text += f"💰 Gesamtkosten: {stats['total_kosten']}€\n"
    text += f"💼 Durchschnitt pro Projekt: {stats['durchschnitt_pro_projekt']:.2f}€\n"
    
    await update.message.reply_text(text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Verarbeite Text-Nachrichten"""
    text = update.message.text
    
    # Wenn wir ein Projekt erstellen
    if context.user_data.get('creating_project'):
        project_name = text
        context.user_data['project_name'] = project_name
        context.user_data['creating_project'] = False
        context.user_data['project_step'] = 'kunde'
        
        await update.message.reply_text(
            f"✅ Projekt '{project_name}' erstellt!\n\n"
            "Kundennamen eingeben (oder /skip):"
        )
        return
    
    # Wenn wir noch einen Kundennamen erwarten
    if context.user_data.get('project_step') == 'kunde':
        if text.lower() != '/skip':
            context.user_data['kunde'] = text
        else:
            context.user_data['kunde'] = ""
        
        pid = storage.add_projekt(
            context.user_data['project_name'],
            kunde=context.user_data.get('kunde', '')
        )
        
        del context.user_data['project_name']
        del context.user_data['project_step']
        
        await update.message.reply_text(
            f"✅ Projekt #{pid} erstellt!\n\n"
            f"Name: {storage.get_projekt(str(pid))['name']}\n"
            f"Kunde: {storage.get_projekt(str(pid)).get('kunde', 'Keine Angabe')}"
        )
        return
    
    # Normales Text-Logging
    if any(x in text.lower() for x in ['projekt', 'stunden', 'arbeit', 'material']):
        # Versuche Projekt-Nummer zu extrahieren
        import re
        projekt_match = re.search(r'projekt\s*(\d+)', text.lower())
        stunden_match = re.search(r'(\d+(?:\.\d+)?)\s*stunde', text.lower())
        
        projekt_id = projekt_match.group(1) if projekt_match else "1"
        stunden = float(stunden_match.group(1)) if stunden_match else 8
        
        storage.log_arbeit(projekt_id, text, stunden)
        await update.message.reply_text(
            f"✅ Arbeit protokolliert!\n"
            f"Projekt #{projekt_id}\n"
            f"Stunden: {stunden}h\n"
            f"Beschreibung: {text[:100]}..."
        )
    else:
        await update.message.reply_text(
            "ℹ️ Ich habe deine Nachricht erhalten.\n\n"
            "Nutze /log zum Protokollieren oder schreib einfach:\n"
            "'Projekt 1: 5 Meter Kabel, 4 Stunden'"
        )

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Verarbeite Sprachnachrichten"""
    try:
        await update.message.reply_text("🔄 Verarbeite Sprachnachricht...")
        
        # Lade Sprachdatei herunter
        voice_file = await update.message.voice.get_file()
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.ogg') as ogg_file:
            await voice_file.download_to_drive(ogg_file.name)
            
            # Konvertiere zu WAV
            audio = AudioSegment.from_ogg(ogg_file.name)
            wav_file = ogg_file.name.replace('.ogg', '.wav')
            audio.export(wav_file, format='wav')
            
            # Spracherkennung
            recognizer = sr.Recognizer()
            with sr.AudioFile(wav_file) as source:
                audio_data = recognizer.record(source)
                text = recognizer.recognize_google(audio_data, language='de-DE')
            
            await update.message.reply_text(f"🎤 **Erkannt:** {text}")
            
            # Verarbeite wie normale Nachricht
            context.user_data['voice_text'] = text
            update.message.text = text
            await handle_message(update, context)
            
            # Cleanup
            os.unlink(ogg_file.name)
            os.unlink(wav_file)
            
    except sr.UnknownValueError:
        await update.message.reply_text("❌ Konnte Sprache nicht verstehen. Versuche es nochmal!")
    except Exception as e:
        await update.message.reply_text(f"❌ Fehler: {str(e)[:100]}")
