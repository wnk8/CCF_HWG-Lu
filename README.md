# Corporate Carbon Footprint HWG Ludwigshafen 2024

Projektarbeit im Modul BNM572 Ausgewählte Nachhaltigkeitsthemen, Teilmodul CCF, WiSe 2026/27.
Gegenstand ist die Treibhausgasbilanz (Scope 1, 2 und 3) eines fiktiven Hochschul-Lehrfalls nach GHG Protocol.

Eine einfache Erklärung von Vorgehen und Rechnung steht in [ERKLAERUNG.md](ERKLAERUNG.md).

## Hinweise

- Alle Organisationen, Belege und Lieferanten im `Studentenpaket/` sind Lehrfalldaten.
- Personen sind pseudonymisiert. P1, P2 und P3 bezeichnen die Gruppenmitglieder, R1 bis R7 die Projektrollen. Die Lehrperson wird nur als Funktion genannt.
- Stand: 07.12.2026. Arbeitsstände sind Entwürfe, solange sie im Register nicht den Status "geprüft" tragen.

## Struktur

| Pfad | Inhalt |
|---|---|
| `00_Kontext_Aufgabenstellung_CCF.md` | Kontext, Methodik und Datenraum der Aufgabe |
| `Studentenpaket/` | Aufgabenstellung v15 und 96 Belege, gegliedert nach Einheit |
| `Datenerfassung CCF1.xlsx` | Excel-Vorlage zur Datenerfassung (Original) |
| `Arbeit/00_*` | Projektplan, Rollen und offene Punkte, Anfragen an Dritte |
| `Arbeit/01_Boundary/` | Organisationsgrenze (AP 1) |
| `Arbeit/02_Register/` | Beleg- und Aktivitätsregister (AP 2, AP 3) |
| `Arbeit/03_Modell/` | Rechenmodell, Prüfprotokoll und externe Faktorquellen (UBA, DESNZ, AIB, IPCC, TREMOD, EPA, GHG Protocol) |
| `Arbeit/03_Modell/Quellen/` | Emissionsfaktorregister (AP 5) und Übersicht externer Daten |
| `Obsidian/` | Obsidian-Vault: Arbeitspakete, Entscheidungen (D), Annahmen (AN), Klärungspunkte (K), Einheiten, Faktoren (F), Quellen (Q), Rollen, Belege |
| `Obsidian/_build/` | Skript `vault_build.py`, das den Vault aus den Registern erzeugt |
| `.obsidian/` | Minimale Vault-Einstellungen |

## ID-System

| Objekt | Format | Beispiel |
|---|---|---|
| Beleg | vorgegeben | G-12 |
| Aktivitätszeile | A-<Scope>-<Nr.> | A-2-004 |
| Emissionsfaktor | F-<Nr.> | F-017 |
| Entscheidung | D-<Nr.> | D-003 |
| Annahme oder Proxy | AN-<Nr.> | AN-008 |
| Offener Punkt | K-<Nr.> | K-01 |

## Nutzung

- Vault öffnen: Repository-Ordner in Obsidian als Vault öffnen, Einstieg `Obsidian/00_Start.md`.
- Vault neu erzeugen: `python3 -m pip install openpyxl python-docx`, dann `python3 Obsidian/_build/vault_build.py "$PWD"`.
- Dateinamen folgen `<Nr>_<Inhalt>_v<Version>_<JJJJ-MM-TT>`. Im Repository liegt jeweils nur die gültige Version.

## Nicht enthalten

Ältere Versionen (`Arbeit/99_Archiv`), Obsidian-Workspace-Dateien, Dubletten, Kick-off-Folien der Lehrveranstaltung und personenbezogene Daten.

## Externe Quellen

Die PDFs und Datensätze unter `Arbeit/03_Modell/` sind öffentlich zugängliche Veröffentlichungen der jeweiligen Herausgeber und unterliegen deren Nutzungsbedingungen. Sie liegen hier nur zur Nachvollziehbarkeit der Faktorwahl.
