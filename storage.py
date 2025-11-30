import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class HandwerkerStorage:
    """Speichert alle Handwerker-Daten in JSON"""
    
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
            "arbeitsprotokoll": []
        }
    
    def save(self):
        """Speichert Daten in JSON"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
    
    # PROJEKTE
    def add_projekt(self, name: str, beschreibung: str = "", kunde: str = ""):
        """Neues Projekt erstellen"""
        projekt_id = len(self.data["projekte"]) + 1
        self.data["projekte"][str(projekt_id)] = {
            "name": name,
            "beschreibung": beschreibung,
            "kunde": kunde,
            "erstellt": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "stunden": 0,
            "kosten": 0,
            "status": "aktiv"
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
            "durchschnitt_pro_projekt": total_kosten / len(projekte) if projekte else 0
        }
