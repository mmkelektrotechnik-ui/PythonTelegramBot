import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class HandwerkerStorage:
    """Speichert alle Handwerker-Daten in JSON"""
    
    # Elektro-Material-Katalog mit Herstellern
    ELECTRICAL_MATERIALS = {
        "Steckdosen": [
            {"name": "Schuko Steckdose", "hersteller": "Siemens Sentiva", "preis": 3.50, "einheit": "Stk"},
            {"name": "Schuko Steckdose", "hersteller": "Legrand Bticino", "preis": 4.20, "einheit": "Stk"},
            {"name": "USB-Steckdose", "hersteller": "Gira E2", "preis": 12.50, "einheit": "Stk"},
            {"name": "Doppel-Steckdose", "hersteller": "Berker S.1", "preis": 8.90, "einheit": "Stk"},
            {"name": "IP44 Außensteckdose", "hersteller": "Busch-Jaeger", "preis": 15.00, "einheit": "Stk"},
        ],
        "Schalter": [
            {"name": "Licht-Schalter", "hersteller": "Siemens Sentiva", "preis": 2.80, "einheit": "Stk"},
            {"name": "Aus-/Wechselschalter", "hersteller": "Legrand Bticino", "preis": 3.50, "einheit": "Stk"},
            {"name": "Taster", "hersteller": "Gira E2", "preis": 4.10, "einheit": "Stk"},
            {"name": "Dimmer-Schalter", "hersteller": "Philips Hue", "preis": 22.00, "einheit": "Stk"},
            {"name": "Bewegungsmelder", "hersteller": "Busch-Jaeger", "preis": 35.50, "einheit": "Stk"},
        ],
        "Unterverteilungen": [
            {"name": "Unterverteilung 12TE", "hersteller": "ABB", "preis": 85.00, "einheit": "Stk"},
            {"name": "Unterverteilung 18TE", "hersteller": "Siemens Sentron", "preis": 120.00, "einheit": "Stk"},
            {"name": "Unterverteilung 24TE", "hersteller": "Eaton Moeller", "preis": 155.00, "einheit": "Stk"},
            {"name": "Elektro-Verteiler IP65", "hersteller": "Legrand Spacial", "preis": 200.00, "einheit": "Stk"},
        ],
        "Zählerschränke": [
            {"name": "Zählerschrank 3-Zähler", "hersteller": "Siemens", "preis": 180.00, "einheit": "Stk"},
            {"name": "Zählerschrank 1-Zähler", "hersteller": "ABB", "preis": 120.00, "einheit": "Stk"},
            {"name": "Zählerschrank 6-Zähler", "hersteller": "Eaton", "preis": 350.00, "einheit": "Stk"},
            {"name": "Sicherungskasten 63A", "hersteller": "Phoenix Contact", "preis": 95.00, "einheit": "Stk"},
        ],
        "Smart Home": [
            {"name": "WLAN-Schalter", "hersteller": "Philips Hue", "preis": 18.00, "einheit": "Stk"},
            {"name": "Smart-Plug", "hersteller": "TP-Link Kasa", "preis": 12.50, "einheit": "Stk"},
            {"name": "Sprachassistent-Hub", "hersteller": "Amazon Echo Dot", "preis": 39.99, "einheit": "Stk"},
            {"name": "Smart-Türklingel", "hersteller": "Logitech Circle", "preis": 89.99, "einheit": "Stk"},
            {"name": "WLAN-Kamera", "hersteller": "Bosch Smart", "preis": 79.99, "einheit": "Stk"},
        ],
        "Kabel & Leitungen": [
            {"name": "Stromkabel 1,5mm²", "hersteller": "Faber", "preis": 0.08, "einheit": "m"},
            {"name": "Stromkabel 2,5mm²", "hersteller": "Lappkabel", "preis": 0.12, "einheit": "m"},
            {"name": "Stromkabel 4mm²", "hersteller": "Siemens", "preis": 0.18, "einheit": "m"},
            {"name": "NYM-Kabel 3x1,5", "hersteller": "Müller", "preis": 0.25, "einheit": "m"},
            {"name": "Steuerleitung 8x0,75", "hersteller": "Phoenix", "preis": 0.45, "einheit": "m"},
        ],
        "Installationsmaterial": [
            {"name": "Leerrohr PVC 20mm", "hersteller": "Flexa", "preis": 0.80, "einheit": "m"},
            {"name": "Kabelkanal 30x50mm", "hersteller": "Legrand", "preis": 1.20, "einheit": "m"},
            {"name": "Dosenmuffe", "hersteller": "Kopp", "preis": 0.35, "einheit": "Stk"},
            {"name": "Abzweigdose", "hersteller": "Gira", "preis": 0.60, "einheit": "Stk"},
            {"name": "Halogen-Einbauleuchte", "hersteller": "Paulmann", "preis": 8.50, "einheit": "Stk"},
        ],
    }
    
    def __init__(self, filename="handwerker_daten.json"):
        self.filename = filename
        self.data = self.load()
    
    def load(self):
        """Lädt Daten aus JSON"""
        if os.path.exists(self.filename):
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "projekte": {},
            "materialien": {},
            "kosten": {},
            "arbeitsprotokoll": [],
            "team": {},
            "urlaub": [],
            "budget": {},
        }
    
    def save(self):
        """Speichert Daten in JSON"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
    
    # PROJEKTE
    def add_projekt(self, name: str, beschreibung: str = "", kunde: str = "", 
                    email: str = "", telefon: str = "", adresse: str = "", 
                    groesse: str = ""):
        """Neues Projekt erstellen"""
        projekt_id = len(self.data["projekte"]) + 1
        self.data["projekte"][str(projekt_id)] = {
            "name": name,
            "beschreibung": beschreibung,
            "kunde": kunde,
            "email": email,
            "telefon": telefon,
            "adresse": adresse,
            "groesse": groesse,
            "erstellt": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "stunden": 0,
            "kosten": 0,
            "status": "aktiv",
            "budget": 0,
            "timeline": []
        }
        self.save()
        return projekt_id
    
    def get_projekte(self):
        """Alle Projekte abrufen"""
        return self.data["projekte"]
    
    def get_projekt(self, projekt_id: str):
        """Ein Projekt abrufen"""
        return self.data["projekte"].get(str(projekt_id))
    
    # ARBEITSPROTOKOLL
    def log_arbeit(self, projekt_id: str, beschreibung: str, stunden: float = 8, 
                   material: Optional[List[str]] = None):
        """Arbeit protokollieren"""
        eintrag = {
            "projekt_id": projekt_id,
            "datum": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "beschreibung": beschreibung,
            "stunden": stunden,
            "material": material or []
        }
        self.data["arbeitsprotokoll"].append(eintrag)
        
        # Stunden und Kosten aktualisieren
        if str(projekt_id) in self.data["projekte"]:
            kosten = stunden * 50  # 50€ pro Stunde (Standard)
            self.data["projekte"][str(projekt_id)]["stunden"] += stunden
            self.data["projekte"][str(projekt_id)]["kosten"] += kosten
        
        self.save()
        return eintrag
    
    def get_arbeitsprotokoll(self, projekt_id: Optional[str] = None):
        """Arbeitsprotokoll abrufen"""
        if projekt_id:
            return [e for e in self.data["arbeitsprotokoll"] if e["projekt_id"] == str(projekt_id)]
        return self.data["arbeitsprotokoll"]
    
    # MATERIALIEN
    def add_material(self, projekt_id: str, name: str, menge: float, einheit: str, kosten: float = 0):
        """Material zu Projekt hinzufügen"""
        if str(projekt_id) not in self.data["projekte"]:
            return None
        
        material = {
            "name": name,
            "menge": menge,
            "einheit": einheit,
            "kosten": kosten,
            "datum": datetime.now().strftime("%d.%m.%Y")
        }
        
        if str(projekt_id) not in self.data["materialien"]:
            self.data["materialien"][str(projekt_id)] = []
        
        self.data["materialien"][str(projekt_id)].append(material)
        self.data["projekte"][str(projekt_id)]["kosten"] += kosten
        self.save()
        return material
    
    def get_materialien(self, projekt_id: str):
        """Materialien für Projekt abrufen"""
        return self.data["materialien"].get(str(projekt_id), [])
    
    def get_electrical_materials(self, kategorie: Optional[str] = None):
        """Elektro-Material-Katalog abrufen"""
        if kategorie:
            return self.ELECTRICAL_MATERIALS.get(kategorie, [])
        return self.ELECTRICAL_MATERIALS
    
    # TEAM & URLAUB
    def add_team_member(self, name: str, rolle: str = "Handwerker", stundensatz: float = 50.0):
        """Teammmitglied hinzufügen"""
        team_id = len(self.data["team"]) + 1
        self.data["team"][str(team_id)] = {
            "name": name,
            "rolle": rolle,
            "stundensatz": stundensatz,
            "hinzugefügt": datetime.now().strftime("%d.%m.%Y")
        }
        self.save()
        return team_id
    
    def add_urlaub(self, team_member_id: str, start_datum: str, end_datum: str, typ: str = "Urlaub"):
        """Urlaub/Abwesenheit eintragen (Format: DD.MM.YYYY)"""
        urlaub_eintrag = {
            "team_member_id": team_member_id,
            "start": start_datum,
            "end": end_datum,
            "typ": typ,
            "erstellt": datetime.now().strftime("%d.%m.%Y")
        }
        self.data["urlaub"].append(urlaub_eintrag)
        self.save()
        return urlaub_eintrag
    
    def get_urlaub(self, team_member_id: Optional[str] = None):
        """Urlaub abrufen"""
        if team_member_id:
            return [u for u in self.data["urlaub"] if u["team_member_id"] == str(team_member_id)]
        return self.data["urlaub"]
    
    # BUDGET
    def set_budget(self, projekt_id: str, budget_betrag: float):
        """Budget für Projekt setzen"""
        self.data["budget"][str(projekt_id)] = {
            "betrag": budget_betrag,
            "erstellt": datetime.now().strftime("%d.%m.%Y")
        }
        self.save()
    
    def get_budget_status(self, projekt_id: str):
        """Budget-Status abrufen"""
        if str(projekt_id) not in self.data["projekte"]:
            return None
        
        projekt = self.data["projekte"][str(projekt_id)]
        budget = self.data["budget"].get(str(projekt_id), {}).get("betrag", 0)
        
        if budget == 0:
            return {"projekt": projekt["name"], "budget": 0, "kosten": projekt["kosten"], "status": "Kein Budget gesetzt"}
        
        remaining = budget - projekt["kosten"]
        percentage = (projekt["kosten"] / budget * 100) if budget > 0 else 0
        
        return {
            "projekt": projekt["name"],
            "budget": budget,
            "kosten": projekt["kosten"],
            "remaining": remaining,
            "percentage": percentage,
            "status": "✅ OK" if remaining >= 0 else "⚠️ ÜBERSCHRITTEN"
        }
    
    # TIMELINE
    def add_timeline_event(self, projekt_id: str, event: str, datum: str, status: str = "geplant"):
        """Timeline-Event hinzufügen (Format: DD.MM.YYYY)"""
        if str(projekt_id) in self.data["projekte"]:
            if "timeline" not in self.data["projekte"][str(projekt_id)]:
                self.data["projekte"][str(projekt_id)]["timeline"] = []
            
            event_eintrag = {
                "event": event,
                "datum": datum,
                "status": status
            }
            self.data["projekte"][str(projekt_id)]["timeline"].append(event_eintrag)
            self.save()
            return event_eintrag
        return None
    
    def get_timeline(self, projekt_id: str):
        """Timeline für Projekt abrufen"""
        projekt = self.get_projekt(str(projekt_id))
        if projekt:
            return projekt.get("timeline", [])
        return []
    
    # STATISTIKEN
    def get_statistiken(self, projekt_id: Optional[str] = None):
        """Statistiken abrufen"""
        if projekt_id:
            projekte = {str(projekt_id): self.data["projekte"].get(str(projekt_id), {})}
        else:
            projekte = self.data["projekte"]
        
        total_stunden = sum(p.get("stunden", 0) for p in projekte.values())
        total_kosten = sum(p.get("kosten", 0) for p in projekte.values())
        
        return {
            "anzahl_projekte": len(projekte),
            "total_stunden": total_stunden,
            "total_kosten": total_kosten,
            "durchschnitt_pro_projekt": total_kosten / len(projekte) if projekte else 0,
            "team_members": len(self.data["team"]),
            "active_urlaub": len([u for u in self.data["urlaub"]])
        }
