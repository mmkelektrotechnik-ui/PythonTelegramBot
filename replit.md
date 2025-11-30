# Handwerker-Telegram-Bot

## Overview
Professioneller Telegram-Bot für Handwerker zur Verwaltung von Projekten, Arbeitszeiten, Materialien und Kostenberechnung mit Sprach- und Text-Interface sowie Plancraft-ähnlichen Features.

## Current Status
- **Status**: ✅ LÄUFT - Vollständig funktionsfähig mit erweiterten Features
- **Language**: Python 3.11
- **Main Libraries**: python-telegram-bot v22.5, SpeechRecognition v3.14.4, pydub v0.25.1
- **Architecture**: Event-driven Bot mit modularer Struktur (bot.py, handlers.py, storage.py)

## Features v2.0

### 🎤 Voice & Text Input
- Automatische Spracherkennung (Deutsch)
- Text-basierte Eingaben
- Natural Language Processing für Projekt-/Material-Erkennung

### 🏗️ Projekt-Management
- Neue Projekte erstellen
- Projekt-Übersicht mit Status
- Kundenassoziation
- Projekt-Beschreibungen

### ⏱️ Arbeitsprotokoll
- Stunden protokollieren
- Arbeits-Beschreibungen
- Datumserfassung
- Material-Zuordnung

### 🧰 Elektro-Material-Datenbank
Vorkonfiguriert mit realen Produkten und Herstellern:

**Kategorien:**
- **Steckdosen**: Schuko, USB, IP44 (Siemens, Legrand, Gira, Busch-Jaeger)
- **Schalter**: Licht, Wechsel, Taster, Dimmer, Bewegungsmelder (Siemens, Legrand, Gira, Philips)
- **Unterverteilungen**: 12TE bis 24TE (ABB, Siemens, Eaton, Legrand)
- **Zählerschränke**: 1-6 Zähler, Sicherungskästen (Siemens, ABB, Phoenix)
- **Smart Home**: WLAN-Schalter, Smart-Plugs, Kameras (Philips, TP-Link, Amazon, Bosch)
- **Kabel**: 1,5-4mm², NYM, Steuerleitungen (Faber, Lappkabel, Müller)
- **Installation**: Leerrohre, Kabelkanäle, Dosen, Leuchten (Flexa, Legrand, Kopp, Gira)

### 💰 Kosten & Budget (Plancraft-Feature)
- Automatische Kostenberechnung (50€/h Arbeitsrate)
- Material-Kostentracking
- Budget setzen pro Projekt
- Budget-Status mit Überschreitungswarnung
- Kostenanalyse & Vergleiche

### 📅 Zeitplanung (Plancraft-Feature)
- Projekt-Timeline mit Events
- Event-Status (geplant, in Arbeit, abgeschlossen)
- Datumsbasierte Planung

### 👥 Team-Management (Plancraft-Feature)
- Team-Mitglieder hinzufügen
- Rollen-Verwaltung
- Stundensätze pro Person
- Urlaub/Abwesenheit-Tracking
- Urlaubstypen (Urlaub, Krankheit, Wetter, etc.)

### 📊 Statistiken & Berichte (Plancraft-Feature)
- Projekt-Übersichten
- Arbeitszeit-Statistiken
- Kostenanalysen
- Detaillierte Projektberichte
- Material-Übersichten

## Verfügbare Commands

### Projekt-Management
- `/newproject` - Neues Projekt erstellen
- `/projects` - Alle Projekte anzeigen
- `/stats` - Statistiken anzeigen

### Material & Elektro-Komponenten
- `/catalog` - Elektro-Material-Katalog durchsuchen
- `/material` - Material zum Projekt hinzufügen

### Kosten & Budget
- `/costs` - Kostenanalyse pro Projekt
- `/budget` - Budget für Projekt setzen
- `/report` - Detaillierter Projektbericht

### Planung & Team
- `/timeline` - Projekt-Zeitpläne anzeigen
- `/team` - Team-Mitglieder verwalten
- `/vacations` - Urlaub/Abwesenheit-Übersicht

### Allgemein
- `/start` - Willkommen & Übersicht
- `/help` - Detaillierte Hilfe

## Projektstruktur
```
.
├── bot.py              # Hauptdatei - Application & Handler-Registrierung
├── handlers.py         # Alle Command/Message/Voice Handler (14 Commands)
├── storage.py          # JSON-Datenspeicherung mit Elektro-Katalog
├── requirements.txt    # Dependencies
├── handwerker_daten.json # Datenbank (wird automatisch erstellt)
├── .gitignore         # Python ignore rules
└── replit.md          # Diese Datei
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
      "status": "aktiv",
      "budget": 1500,
      "timeline": [
        {"event": "Planung", "datum": "01.12.2025", "status": "abgeschlossen"},
        {"event": "Installation", "datum": "15.12.2025", "status": "geplant"}
      ]
    }
  },
  "team": {
    "1": {
      "name": "Max Müller",
      "rolle": "Elektrotechniker",
      "stundensatz": 55.0
    }
  },
  "urlaub": [
    {
      "team_member_id": "1",
      "start": "01.12.2025",
      "end": "10.12.2025",
      "typ": "Urlaub"
    }
  ],
  "budget": {
    "1": {"betrag": 1500, "erstellt": "30.11.2025"}
  }
}
```

### Handler-Struktur (14 Commands)
1. `start` - Hauptmenü
2. `help_command` - Hilfe & Erklärungen
3. `newproject` - Projekt-Dialog
4. `projects_command` - Projekt-Liste
5. `stats_command` - Statistiken
6. `catalog_command` - Elektro-Material-Katalog
7. `material_command` - Material-Dialog
8. `costs_command` - Kostenanalyse
9. `budget_command` - Budget-Dialog
10. `timeline_command` - Zeitplan
11. `team_command` - Team-Übersicht
12. `vacations_command` - Urlaub-Management
13. `report_command` - Projektbericht
14. `handle_message` - Text-Eingabe
15. `handle_voice` - Spracherkennung

### Elektro-Material-Katalog
50+ Produkte von bekannten Herstellern mit realistischen Preisen:
- Siemens, Legrand, Gira, Busch-Jaeger
- ABB, Eaton, Phoenix Contact
- Philips Hue, TP-Link, Bosch Smart

## Verwendung

### Bot starten
```bash
python bot.py
```

### Mit Telegram verbinden
1. Bot-Token in `TELEGRAM_BOT_TOKEN` Secret speichern
2. Bot starten
3. Telegram Bot suchen und /start schreiben

### Beispiel-Workflows

**Projekt erstellen:**
```
/newproject
→ Name: "Müller-Haus"
→ Kunde: "Max Müller"
```

**Material hinzufügen:**
```
/material
→ Projekt-Nr: 1
→ Material: "5x Schuko Steckdosen Siemens"
→ Menge: 5
→ Kosten: 17,50€
```

**Budget setzen:**
```
/budget
→ Projekt-Nr: 1
→ Betrag: 1500€
→ Status wird automatisch berechnet
```

**Sprachnachricht (z.B.):**
```
"Projekt 1: Elektrische Leitungen in Wohnzimmer verlegt, 6 Stunden"
→ Auto-erkannt und protokolliert
```

## Erweiterungsmöglichkeiten

- PDF-Export von Berichten
- Integration mit DATEV (Buchhaltung)
- Mobile Push-Benachrichtigungen
- Automatische Rechnungsgenerierung
- Kundenverwaltung (separate Datenbank)
- Multi-Language Support
- Integration mit Google Calendar

## Recent Changes
- **30.11.2025**: v2.0 Release
  - ✅ 14 Commands implementiert
  - ✅ Elektro-Material-Datenbank (50+ Produkte)
  - ✅ Budget-Management mit Overflow-Warnung
  - ✅ Team & Urlaub-Verwaltung
  - ✅ Projekt-Timeline mit Events
  - ✅ Detaillierte Projektberichte
  - ✅ Kostenanalyse-Tools
  - ✅ Plancraft-Feature-Parity
