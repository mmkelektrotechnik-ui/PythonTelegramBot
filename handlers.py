from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
import speech_recognition as sr
from pydub import AudioSegment
import tempfile
import os
import re
from storage import HandwerkerStorage

storage = HandwerkerStorage()

# COMMAND HANDLER
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start command"""
    text = """
🛠️ **HANDWERKER-BOT v2.0** ✨

Willkommen! Ich bin dein digitaler Elektro-Assistent.

**📋 Projekt-Management:**
/neusprojekt - Neues Projekt erstellen
/projekte - Alle Projekte anzeigen
/log - Arbeit protokollieren (Text)
/statistiken - Statistiken anzeigen

**🧰 Materialien & Kosten:**
/katalog - Elektro-Material-Katalog
/material - Material hinzufügen
/kosten - Kostenanalyse
/budget - Budget für Projekt

**📅 Planung & Team:**
/zeitplan - Projekt-Zeitplan
/team - Team-Verwaltung
/urlaub - Urlaub/Abwesenheit
/bericht - Projektbericht

**💡 Tipp: Schreib einfach eine Sprachnachricht!**
"""
    await update.message.reply_text(text)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Help command"""
    text = """
📖 **HILFE - Commands Erklärt:**

**Projekte verwalten:**
/neusprojekt - Neues Projekt
/projekte - Alle Projekte
/editproject - Bearbeiten

**Arbeiten dokumentieren:**
/log - Protokollieren
🎤 Sprachnachricht - Auto-Erkennung

**Materialien & Elektro:**
/katalog - Elektro-Material-Katalog
/material - Material zuordnen
/materialien [Nr] - Projekt-Materialien

**Kosten & Budget:**
/kosten - Kostenanalyse
/budget - Budget-Planung
/bericht - Detailbericht

**Planung & Team:**
/zeitplan - Projekt-Zeitplan
/team - Team-Verwaltung
/urlaub - Urlaub-Management
"""
    await update.message.reply_text(text)

async def newproject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Neues Projekt erstellen"""
    context.user_data['creating_project'] = True
    await update.message.reply_text("📝 **Neues Projekt erstellen**\n\nWie heißt das Projekt?")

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
        text += f"   ⏱️ {p['stunden']}h | 💰 {p['kosten']}€\n"
        text += f"   Status: {p['status']}\n\n"
    
    await update.message.reply_text(text)

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Zeige Statistiken"""
    stats = storage.get_statistiken()
    
    text = "📊 **STATISTIKEN:**\n\n"
    text += f"🏗️ Anzahl Projekte: {stats['anzahl_projekte']}\n"
    text += f"⏱️ Gesamtstunden: {stats['total_stunden']}h\n"
    text += f"💰 Gesamtkosten: {stats['total_kosten']}€\n"
    text += f"💼 Durchschnitt/Projekt: {stats['durchschnitt_pro_projekt']:.2f}€\n"
    text += f"👥 Team-Mitglieder: {stats['team_members']}\n"
    
    await update.message.reply_text(text)

async def catalog_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Zeige Elektro-Material-Katalog"""
    materials = storage.get_electrical_materials()
    
    text = "🔌 **ELEKTRO-MATERIAL-KATALOG**\n\n"
    
    for kategorie, items in materials.items():
        text += f"📦 **{kategorie}:**\n"
        for item in items[:2]:  # Zeige erste 2 pro Kategorie
            text += f"  • {item['name']}\n"
            text += f"    Hersteller: {item['hersteller']}\n"
            text += f"    Preis: {item['preis']}€ pro {item['einheit']}\n"
        if len(items) > 2:
            text += f"  ... und {len(items)-2} weitere\n"
        text += "\n"
    
    text += "\n💡 Tipp: /material um Material zuordnen"
    await update.message.reply_text(text)

async def material_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Material hinzufügen"""
    context.user_data['adding_material'] = True
    context.user_data['material_step'] = 'projekt'
    
    text = "🛠️ **Material hinzufügen**\n\n"
    text += "In welchem Projekt? (Projekt-Nr eingeben)"
    
    await update.message.reply_text(text)

async def costs_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Kostenanalyse"""
    projekte = storage.get_projekte()
    
    if not projekte:
        await update.message.reply_text("❌ Keine Projekte vorhanden.")
        return
    
    text = "💰 **KOSTENANALYSE:**\n\n"
    
    for pid, p in projekte.items():
        text += f"#{pid} - {p['name']}\n"
        text += f"  Arbeitskosten: {p['stunden']}h × 50€ = {p['stunden']*50}€\n"
        text += f"  Materialkosten: {p['kosten']-p['stunden']*50}€\n"
        text += f"  **Gesamt: {p['kosten']}€**\n\n"
    
    await update.message.reply_text(text)

async def budget_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Budget-Management"""
    context.user_data['setting_budget'] = True
    context.user_data['budget_step'] = 'projekt'
    
    text = "💼 **Budget setzen**\n\n"
    text += "Für welches Projekt? (Projekt-Nr eingeben)"
    
    await update.message.reply_text(text)

async def timeline_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Projekt-Zeitplan"""
    projekte = storage.get_projekte()
    
    if not projekte:
        await update.message.reply_text("❌ Keine Projekte vorhanden.")
        return
    
    text = "📅 **PROJEKT-ZEITPLÄNE:**\n\n"
    
    for pid, p in projekte.items():
        timeline = p.get("timeline", [])
        text += f"#{pid} - {p['name']}\n"
        
        if timeline:
            for event in timeline:
                text += f"  📌 {event['datum']}: {event['event']} ({event['status']})\n"
        else:
            text += f"  ℹ️ Keine Events geplant\n"
        text += "\n"
    
    text += "💡 Tipp: /neuertermin um Events hinzuzufügen"
    await update.message.reply_text(text)

async def team_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Team-Verwaltung"""
    team = storage.data["team"]
    
    if not team:
        text = "👥 **TEAM-VERWALTUNG**\n\nKein Team vorhanden.\n"
        text += "Beispiel zum Hinzufügen: /teamhinzu Max Müller"
    else:
        text = "👥 **TEAM-MITGLIEDER:**\n\n"
        for tid, member in team.items():
            text += f"#{tid} - {member['name']}\n"
            text += f"  Rolle: {member['rolle']}\n"
            text += f"  Stundensatz: {member['stundensatz']}€/h\n\n"
    
    await update.message.reply_text(text)

async def vacations_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Urlaub/Abwesenheit"""
    urlaub = storage.get_urlaub()
    
    if not urlaub:
        text = "🏖️ **URLAUB/ABWESENHEIT**\n\nKein Urlaub eingetragen.\n"
        text += "Beispiel: /urlaubhinzu 1 01.12.2025 10.12.2025"
    else:
        text = "🏖️ **URLAUB/ABWESENHEIT:**\n\n"
        for u in urlaub:
            team_member = storage.data["team"].get(u["team_member_id"], {})
            text += f"👤 {team_member.get('name', 'Unbekannt')}\n"
            text += f"  {u['start']} bis {u['end']}\n"
            text += f"  Typ: {u['typ']}\n\n"
    
    await update.message.reply_text(text)

async def report_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Projektbericht erstellen"""
    projekte = storage.get_projekte()
    
    if not projekte:
        await update.message.reply_text("❌ Keine Projekte vorhanden.")
        return
    
    text = "📋 **PROJEKTBERICHT**\n\n"
    
    for pid, p in projekte.items():
        text += f"{'='*40}\n"
        text += f"Projekt #{pid}: {p['name']}\n"
        text += f"{'='*40}\n"
        text += f"Kunde: {p.get('kunde', 'Keine Angabe')}\n"
        text += f"Status: {p['status']}\n"
        text += f"Erstellt: {p['erstellt']}\n\n"
        
        text += f"⏱️ ARBEITSZEIT:\n"
        text += f"  Gesamtstunden: {p['stunden']}h\n"
        text += f"  Stundensatz: 50€/h\n"
        text += f"  Arbeitskosten: {p['stunden']*50}€\n\n"
        
        materialien = storage.get_materialien(str(pid))
        text += f"📦 MATERIALIEN: {len(materialien)} Items\n"
        text += f"  Materialkosten: {p['kosten']-p['stunden']*50}€\n\n"
        
        text += f"💰 GESAMTKOSTEN: {p['kosten']}€\n\n"
    
    await update.message.reply_text(text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Verarbeite Text-Nachrichten"""
    text = update.message.text
    
    # Projekt erstellen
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
            f"✅ Projekt #{pid} erstellt!\n"
            f"Name: {storage.get_projekt(str(pid))['name']}\n"
            f"Kunde: {storage.get_projekt(str(pid)).get('kunde', 'Keine Angabe')}"
        )
        return
    
    # Material hinzufügen
    if context.user_data.get('adding_material'):
        if context.user_data.get('material_step') == 'projekt':
            context.user_data['material_projekt'] = text
            context.user_data['material_step'] = 'name'
            await update.message.reply_text("Material-Name eingeben:")
            return
        
        if context.user_data.get('material_step') == 'name':
            context.user_data['material_name'] = text
            context.user_data['material_step'] = 'menge'
            await update.message.reply_text("Menge eingeben:")
            return
        
        if context.user_data.get('material_step') == 'menge':
            context.user_data['material_menge'] = float(text)
            context.user_data['material_step'] = 'kosten'
            await update.message.reply_text("Kosten eingeben (€):")
            return
        
        if context.user_data.get('material_step') == 'kosten':
            kosten = float(text)
            storage.add_material(
                context.user_data['material_projekt'],
                context.user_data['material_name'],
                context.user_data['material_menge'],
                "Stk",
                kosten
            )
            
            del context.user_data['adding_material']
            del context.user_data['material_step']
            
            await update.message.reply_text("✅ Material hinzugefügt!")
            return
    
    # Budget setzen
    if context.user_data.get('setting_budget'):
        if context.user_data.get('budget_step') == 'projekt':
            context.user_data['budget_projekt'] = text
            context.user_data['budget_step'] = 'betrag'
            await update.message.reply_text("Budget-Betrag eingeben (€):")
            return
        
        if context.user_data.get('budget_step') == 'betrag':
            betrag = float(text)
            storage.set_budget(context.user_data['budget_projekt'], betrag)
            
            del context.user_data['setting_budget']
            del context.user_data['budget_step']
            
            await update.message.reply_text(f"✅ Budget von {betrag}€ gesetzt!")
            return
    
    # Wenn wir auf Stundeneingabe warten (nach Sprachnachricht ohne Stunden)
    if context.user_data.get('pending_hours'):
        pending = context.user_data['pending_hours']
        try:
            stunden = float(text.replace(',', '.'))
            storage.log_arbeit(pending['projekt_id'], pending['description'], stunden)
            del context.user_data['pending_hours']
            
            await update.message.reply_text(
                f"✅ Arbeit protokolliert!\n"
                f"Projekt #{pending['projekt_id']}\n"
                f"Stunden: {stunden}h"
            )
        except ValueError:
            await update.message.reply_text(
                "❌ Bitte gib eine Zahl ein (z.B. '6' oder '6.5')"
            )
        return
    
    # Normales Text-Logging
    if any(x in text.lower() for x in ['projekt', 'stunden', 'arbeit', 'material']):
        projekt_match = re.search(r'projekt\s*(\d+)', text.lower())
        stunden_match = re.search(r'(\d+(?:[.,]\d+)?)\s*(?:stunde|std|h)', text.lower())
        
        projekt_id = projekt_match.group(1) if projekt_match else "1"
        
        if stunden_match:
            stunden = float(stunden_match.group(1).replace(',', '.'))
        else:
            await update.message.reply_text(
                f"⏱️ Wie viele Stunden? (z.B. '6' oder '6.5')"
            )
            context.user_data['pending_hours'] = {
                'projekt_id': projekt_id,
                'description': text,
                'waiting_for_hours': True
            }
            return
        
        storage.log_arbeit(projekt_id, text, stunden)
        await update.message.reply_text(
            f"✅ Arbeit protokolliert!\n"
            f"Projekt #{projekt_id}\n"
            f"Stunden: {stunden}h\n"
            f"Beschreibung: {text[:100]}..."
        )
    else:
        await update.message.reply_text(
            "ℹ️ Nachricht erhalten.\n\n"
            "Format: 'Projekt 1: 5 Meter Kabel, 4 Stunden' oder\n"
            "'Neues Projekt für Ali Safari'"
        )

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Verarbeite Sprachnachrichten"""
    try:
        await update.message.reply_text("🔄 Verarbeite Sprachnachricht...")
        
        voice_file = await update.message.voice.get_file()
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.ogg') as ogg_file:
            await voice_file.download_to_drive(ogg_file.name)
            
            audio = AudioSegment.from_ogg(ogg_file.name)
            wav_file = ogg_file.name.replace('.ogg', '.wav')
            audio.export(wav_file, format='wav')
            
            recognizer = sr.Recognizer()
            with sr.AudioFile(wav_file) as source:
                audio_data = recognizer.record(source)
                recognized_text = recognizer.recognize_google(audio_data, language='de-DE')
            
            await update.message.reply_text(f"🎤 **Erkannt:** {recognized_text}")
            
            # Verarbeite erkannte Sprache
            lower_text = recognized_text.lower()
            
            # Prüfe ob es um ein "neues Projekt" geht
            if any(x in lower_text for x in ['neues projekt', 'neue projekt', 'projekt erstellen']):
                # Extrahiere alle Informationen
                kunde_match = re.search(r'(?:bauherr|kunde)\s+(?:ist\s+)?([^,\.]+)', lower_text)
                kunde = kunde_match.group(1).strip() if kunde_match else "Nicht angegeben"
                
                # Email extrahieren
                email_match = re.search(r'(?:e-?mail|mail)\s*(?:adresse|ist)?\s*([^\s]+@[^\s]+|[^\s]+\s+at\s+[^\s]+)', lower_text)
                email = email_match.group(1).replace(' at ', '@') if email_match else ""
                
                # Telefon extrahieren
                telefon_match = re.search(r'(?:telefon|handy|nummer)\s*(?:ist)?\s*([0-9\s\-\+/]+)', lower_text)
                telefon = telefon_match.group(1).strip() if telefon_match else ""
                
                # Adresse extrahieren
                adresse_match = re.search(r'(?:wohnt|adresse|straße)\s*(?:privat\s+)?(?:in\s+)?([^,\.]+(?:straße|str)[^,\.]*)', lower_text)
                adresse = adresse_match.group(1).strip() if adresse_match else ""
                
                # Größe/Quadratmeter extrahieren
                groesse_match = re.search(r'(\d+)\s*(?:quadrat)?meter', lower_text)
                groesse = groesse_match.group(0) if groesse_match else ""
                
                pid = storage.add_projekt(
                    name=recognized_text[:50],
                    kunde=kunde,
                    email=email,
                    telefon=telefon,
                    adresse=adresse,
                    groesse=groesse,
                    beschreibung=recognized_text
                )
                
                text_response = f"✅ Neues Projekt erstellt!\nProjekt #{pid}\nKunde: {kunde}\n"
                if email:
                    text_response += f"📧 Email: {email}\n"
                if telefon:
                    text_response += f"📞 Telefon: {telefon}\n"
                if adresse:
                    text_response += f"📍 Adresse: {adresse}\n"
                if groesse:
                    text_response += f"📐 Größe: {groesse}\n"
                text_response += f"📝 Beschreibung: {recognized_text[:80]}..."
                
                await update.message.reply_text(text_response)
            
            # Prüfe ob es um Arbeitsprotokoll geht
            elif any(x in lower_text for x in ['projekt', 'stunden', 'arbeit', 'installation', 'verlegt', 'installiert']):
                projekt_match = re.search(r'(?:projekt\s*)?(\d+)', lower_text)
                stunden_match = re.search(r'(\d+(?:[.,]\d+)?)\s*(?:stunde|std|h)', lower_text)
                
                projekt_id = projekt_match.group(1) if projekt_match else "1"
                stunden = float(stunden_match.group(1).replace(',', '.')) if stunden_match else None
                
                # Wenn keine Stunden erkannt, frag nach
                if stunden is None:
                    context.user_data['pending_hours'] = {
                        'projekt_id': projekt_id,
                        'description': recognized_text,
                        'waiting_for_hours': True
                    }
                    await update.message.reply_text(
                        f"📝 Arbeit erkannt für Projekt #{projekt_id}:\n"
                        f"'{recognized_text[:80]}...'\n\n"
                        f"⏱️ Wie viele Stunden? (z.B. '6' oder '6.5')"
                    )
                else:
                    storage.log_arbeit(projekt_id, recognized_text, stunden)
                    await update.message.reply_text(
                        f"✅ Arbeit protokolliert!\n"
                        f"Projekt #{projekt_id}\n"
                        f"Stunden: {stunden}h\n"
                        f"Beschreibung: {recognized_text[:100]}..."
                    )
            else:
                await update.message.reply_text(
                    "ℹ️ Sprachnachricht erhalten.\n\n"
                    "Format: 'Neues Projekt: Ali Safari...' oder\n"
                    "'Projekt 1: Installation durchgeführt, 6 Stunden'"
                )
            
            os.unlink(ogg_file.name)
            os.unlink(wav_file)
            
    except sr.UnknownValueError:
        await update.message.reply_text("❌ Konnte Sprache nicht verstehen. Versuche nochmal!")
    except Exception as e:
        await update.message.reply_text(f"❌ Fehler: {str(e)[:100]}")
