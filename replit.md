# Handwerker-Telegram-Bot

## Overview
Professioneller Telegram-Bot für Handwerker zur Verwaltung von Projekten, Arbeitszeiten, Materialien und Kostenberechnung mit Sprach- und Text-Interface.

## Current Status
- **Status**: ✅ LÄUFT - Vollständig funktionsfähig
- **Language**: Python 3.11
- **Main Libraries**: python-telegram-bot v22.5, SpeechRecognition v3.14.4, pydub v0.25.1
- **Architecture**: Event-driven Bot mit modularer Struktur

## Features
- **Voice-Nachrichten**: Automatische Spracherkennung (Deutsch)
- **Projekt-Management**: Neue Projekte erstellen und verwalten
- **Arbeitsprotokoll**: Stunden, Beschreibungen, Daten protokollieren
- **Material-Verwaltung**: Material hinzufügen mit Kosten
- **Statistiken**: Auswertungen nach Stunden, Kosten, Projekte
- **Daten-Speicherung**: JSON-basiert, persistent
- **Text & Sprache**: Beide Eingabemethoden unterstützt

## Verfügbare Commands
- `/start` - Willkommen & Übersicht
- `/help` - Detaillierte Hilfe
- `/newproject` - Neues Projekt erstellen
- `/projects` - Alle Projekte anzeigen
- `/stats` - Statistiken (Stunden, Kosten)
- 🎤 `Sprachnachricht` - Automatisch erkannt und protokolliert

## Projektstruktur
```
.
├── bot.py              # Hauptdatei - Application & Handler-Registrierung
├── handlers.py         # Alle Command/Message/Voice Handler
├── storage.py          # JSON-Datenspeicherung (Projekte, Material, Arbeit)
├── requirements.txt    # Dependencies
├── handwerker_daten.json # Datenbank (wird automatisch erstellt)
├── .gitignore         # Python ignore rules
└── replit.md          # Diese Datei
```

## Wie es funktioniert

### 1. Sprachbefehle
Schreib einfach eine Sprachnachricht:
- "Projekt 1: 5 Meter Kabel verlegt, 3 Stunden"
- "Steckdosen installiert"
- "Material: 10 Fliesen, 50 Euro"

Die KI erkennt:
- Projekt-Nummer
- Arbeits-Beschreibung
- Stunden
- Material & Kosten

### 2. Text-Eingabe
Alternativ per Text mit Struktur:
```
Projekt 1: Elektroarbeiten durchgeführt, 4 Stunden
```

### 3. Projekte verwalten
```
/newproject → Projektname eingeben → Kunde eingeben
```

### 4. Statistiken abrufen
```
/stats → Zeigt Gesamtstunden, Kosten, Durchschnitte
/projects → Listet alle Projekte mit Details
```

## Technische Details

### Storage-Struktur (JSON)
```json
{
  "projekte": {
    "1": {
      "name": "Müller-Haus",
      "kunde": "Max Müller",
      "stunden": 24,
      "kosten": 1200,
      "status": "aktiv"
    }
  },
  "arbeitsprotokoll": [
    {
      "projekt_id": "1",
      "datum": "30.11.2025 12:30",
      "beschreibung": "Kabel verlegt",
      "stunden": 8
    }
  ],
  "materialien": {
    "1": [
      {
        "name": "Stromkabel",
        "menge": 50,
        "einheit": "m",
        "kosten": 100
      }
    ]
  }
}
```

### Handler (handlers.py)
- `start` - Startscreen
- `help_command` - Detaillierte Hilfe
- `newproject` - Multi-step Dialog für Projekte
- `projects_command` - Projekt-Übersicht
- `stats_command` - Statistiken
- `handle_message` - Text-Eingaben
- `handle_voice` - Spracherkennung (Google Speech-to-Text)

### Storage (storage.py)
- Projekte CRUD (Create, Read, Update)
- Arbeitsprotokoll-Logging
- Materialien-Verwaltung
- Automatische Kostenberechnung
- Statistik-Aggregation

## Erweiterungsmöglichkeiten

### Kosten-Features
```python
# Automatische Kostenberechnung pro Projekt
stundensatz = 50  # €/Stunde (konfigurierbar)
material_kosten = sum(material["kosten"])
```

### PDF-Export
```python
# Mit reportlab/weasyprint
project.to_pdf()
```

### Zeiterfassung
```python
# Automatische Pause-Erkennung
track_arbeitszeit(start, end, pause)
```

### Kundenverwaltung
```python
# Separate Kunden-Verwaltung
kunde.add_projekt()
kunde.get_all_projekte()
```

## Spracherkennung Details
- **Engine**: Google Speech Recognition (kostenlos)
- **Sprache**: Deutsch (de-DE)
- **Format**: OGG (Telegram) → WAV (Processing)
- **Fallback**: Fehlerbehandlung bei missverstandener Sprache

## Dependencies
```
python-telegram-bot==22.5   # Telegram Bot Framework
SpeechRecognition==3.14.4   # Speech-to-Text
pydub==0.25.1              # Audio-Konvertierung
requests==2.32.5           # HTTP Requests
ffmpeg (System)            # Audio-Processing
```

## Verwendung

### Bot starten
```bash
python bot.py
```

### Mit Telegram verbinden
1. Bot-Token in `TELEGRAM_BOT_TOKEN` Secret speichern
2. Bot starten
3. Telegram Bot suchen und /start schreiben

### Daten exportieren
```python
from storage import HandwerkerStorage
storage = HandwerkerStorage()
stats = storage.get_statistiken()
print(stats)
```

## Recent Changes
- **30.11.2025**: Komplette Handwerker-App implementiert
  - ✅ Modular strukturiert (bot.py, handlers.py, storage.py)
  - ✅ Voice-Recognition mit Deutsch
  - ✅ Projekt-Management
  - ✅ Arbeitsprotokoll
  - ✅ Material-Verwaltung
  - ✅ Statistiken
  - ✅ JSON-Persistenz
