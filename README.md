# 🛠️ Handwerker-Telegram-Bot v2.0

Professioneller Telegram-Bot für Handwerker/Elektrotechniker zur Verwaltung von Projekten, Arbeitszeiten, Materialien und Kostenberechnung.

## 📋 Voraussetzungen

- **Python 3.9+** (getestet mit 3.11)
- **pip** (Python Package Manager)
- **Telegram Bot Token** von [@BotFather](https://t.me/botfather)

## 🚀 Installation & Setup

### 1. Repository klonen oder Dateien kopieren

```bash
# Mit Git (falls verfügbar)
git clone <repository-url>
cd handwerker-telegram-bot

# ODER: Dateien manuell kopieren:
# - bot.py
# - handlers.py
# - storage.py
# - requirements.txt
```

### 2. Python-Umgebung einrichten

```bash
# Virtuelle Umgebung erstellen (optional aber empfohlen)
python -m venv venv

# Aktivieren:
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3. Dependencies installieren

```bash
pip install -r requirements.txt
```

### 4. Bot-Token konfigurieren

```bash
# Wichtig: Telegram Bot-Token als Umgebungsvariable setzen

# Windows (Command Prompt):
set TELEGRAM_BOT_TOKEN=dein_token_hier

# Windows (PowerShell):
$env:TELEGRAM_BOT_TOKEN="dein_token_hier"

# Linux/Mac:
export TELEGRAM_BOT_TOKEN=dein_token_hier

# ODER: .env Datei erstellen (im selben Verzeichnis wie bot.py)
# Inhalt:
TELEGRAM_BOT_TOKEN=dein_token_hier
```

### 5. Bot starten

```bash
python bot.py
```

**Output sollte sein:**
```
🤖 Bot gestartet!
```

---

## 📱 Telegram Bot erstellen

1. Öffne [@BotFather](https://t.me/botfather) auf Telegram
2. Schreib `/newbot`
3. Folge den Schritten
4. Kopiere deinen **Bot Token** (z.B. `123456789:ABCdefGHIjklmNOpqrsTUVwxyz`)
5. Setze diesen Token als `TELEGRAM_BOT_TOKEN` (siehe oben)

---

## 🎮 Alle Commands

| Command | Funktion |
|---------|----------|
| `/start` | Bot-Übersicht |
| `/hilfe` | Hilfe anzeigen |
| `/neusprojekt` | Neues Projekt erstellen |
| `/projekte` | Alle Projekte anzeigen |
| `/statistiken` | Statistiken zeigen |
| `/katalog` | Elektro-Material-Katalog |
| `/material` | Material hinzufügen |
| `/kosten` | Kostenanalyse |
| `/budget` | Budget setzen |
| `/zeitplan` | Projekt-Zeitplan |
| `/team` | Team-Verwaltung |
| `/urlaub` | Urlaub/Abwesenheit |
| `/bericht` | Projektbericht |

---

## 📂 Dateistruktur

```
handwerker-telegram-bot/
├── bot.py                    # Hauptdatei - Application & Handler-Registrierung
├── handlers.py               # Alle Command/Message/Voice Handler
├── storage.py                # JSON-Datenspeicherung mit Elektro-Katalog
├── requirements.txt          # Python Dependencies
├── handwerker_daten.json     # Datenbank (wird automatisch erstellt)
├── README.md                 # Diese Datei
├── .gitignore               # Git ignore rules
└── .env.example             # Umgebungsvariablen-Template
```

---

## 💾 Datenspeicherung

Alle Daten werden in `handwerker_daten.json` gespeichert:

```json
{
  "projekte": {...},
  "materialien": {...},
  "team": {...},
  "urlaub": [...],
  "budget": {...},
  "arbeitsprotokoll": [...]
}
```

Die Datei wird automatisch erstellt bei der ersten Verwendung.

---

## 🎤 Sprach-Features

Der Bot erkennt **automatisch** Sprachnachrichten in **Deutsch**:

```
Beispiel: "Projekt 1: Elektrische Installation, 6 Stunden"
→ Bot erkennt das automatisch und speichert es
```

---

## ⚙️ Technische Details

### Libraries

- **python-telegram-bot** (22.5) - Telegram Bot API
- **SpeechRecognition** (3.14.4) - Spracherkennung (Google API)
- **pydub** (0.25.1) - Audio-Verarbeitung
- **ffmpeg** - Audio-Konvertierung

### Kosten-Berechnung

Standard-Stundensatz: **50€/h** (konfigurierbar in `storage.py`)

### Material-Katalog

50+ vorkonfigurierte Elektro-Produkte von bekannten Herstellern:
- Siemens, Legrand, Gira, Busch-Jaeger
- ABB, Eaton, Phoenix Contact
- Philips Hue, TP-Link, Bosch Smart
- Und mehr...

---

## 🔧 Konfiguration anpassen

### Stundensatz ändern

In `storage.py` (Zeile 69):

```python
kosten = stunden * 50  # Hier 50 ändern auf dein Sätze
```

### Neue Materialien hinzufügen

In `storage.py` in der `ELECTRICAL_MATERIALS` dict:

```python
"Neue Kategorie": [
    {"name": "Produkt", "hersteller": "Hersteller", "preis": 9.99, "einheit": "Stk"},
]
```

---

## 🐛 Fehlerbehebung

### `ModuleNotFoundError: No module named 'telegram'`

```bash
pip install python-telegram-bot==22.5
```

### `speech_recognition.UnknownValueError`

Bot konnte Sprache nicht verstehen. Nutzer sollte nochmal versuchen.

### Bot startet nicht

Prüfe:
1. `TELEGRAM_BOT_TOKEN` gesetzt? (`echo $TELEGRAM_BOT_TOKEN`)
2. Internet-Verbindung?
3. Token gültig und kein Typo?

---

## 📦 Produktiv-Deployment

Zum Ausführen auf einem Server (z.B. VPS, RaspberryPi):

```bash
# 1. In Screen/Tmux starten (läuft im Hintergrund)
screen -S telegram-bot

# 2. Bot starten
python bot.py

# 3. Screen verlassen (Strg+A, dann D)

# 4. Später wieder verbinden
screen -r telegram-bot
```

---

## 📧 Kontakt & Support

Bot Version: **2.0**  
Letzte Änderung: 30.11.2025

---

## 📝 Lizenz

Dieses Projekt ist frei verwendbar für private und kommerzielle Zwecke.
