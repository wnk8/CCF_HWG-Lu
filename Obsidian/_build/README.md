---
typ: "hilfe"
tags:
  - "typ/hilfe"
---
# Vault neu erzeugen

1. Terminal im Projektordner öffnen.
2. Einmalig: `python3 -m pip install openpyxl python-docx`
3. `python3 Obsidian/_build/vault_build.py "$PWD"`

Das Skript liest jeweils die neueste Version von Register, Faktorregister, Boundary, Rollen und Anfragen (außerhalb von `Arbeit/99_Archiv`).

- Überschrieben wird nur der automatisch erzeugte Teil einer Notiz. Text unter der Zeile `AUTO ENDE` bleibt erhalten.
- Projektstand der Arbeitspakete: Variable `AP_STATUS` oben im Skript.
- Dateien außerhalb von `Obsidian/` und bestehende `.obsidian`-Einstellungen werden nicht verändert.
- Notizen zu IDs, die aus einem Register entfernt wurden, bleiben stehen und sind von Hand zu prüfen.
- Zahlenwerte stehen nur in den Registern (G5).
