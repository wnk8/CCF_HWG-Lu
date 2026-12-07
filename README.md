# Corporate Carbon Footprint HWG Ludwigshafen 2024

Projektarbeit im Modul BNM572 Ausgewählte Nachhaltigkeitsthemen, Teilmodul CCF, WiSe 2026/27.
Diese Seite erklärt in einfachen Worten, was gemacht und was berechnet wird, und wo die Dateien liegen.

## Hinweise

- Alle Organisationen, Belege und Lieferanten im `Studentenpaket/` sind Lehrfalldaten.
- Personen sind pseudonymisiert. P1, P2 und P3 bezeichnen die Gruppenmitglieder, R1 bis R7 die Projektrollen. Die Lehrperson wird nur als Funktion genannt.
- Stand: 07.12.2026. Arbeitsstände sind Entwürfe, solange sie im Register nicht den Status "geprüft" tragen.

## 1. Worum geht es?

Eine Hochschule verursacht Treibhausgase. Sie heizt Gebäude, verbraucht Strom, kauft Material ein, und ihre Beschäftigten reisen und pendeln. Wir berechnen, wie viel das im Jahr 2024 war. Das Ergebnis heißt **Corporate Carbon Footprint (CCF)** und wird in Tonnen CO₂-Äquivalent (t CO₂e) angegeben.

Die Hochschule ist ein **Lehrfall**. Sie ist an die HWG Ludwigshafen angelehnt. Firmen, Rechnungen und Lieferanten sind fiktiv. Grundlage ist der internationale Standard **GHG Protocol**.

## 2. Die Grundidee der Rechnung

Jede Emission entsteht aus zwei Zahlen:

$$\text{Emission} = \text{Aktivität} \times \text{Emissionsfaktor}$$

- **Aktivität**: eine messbare Menge aus einem Beleg, zum Beispiel 100.000 kWh Strom oder 5.000 Liter Diesel.
- **Emissionsfaktor**: wie viel CO₂e pro Einheit entsteht, zum Beispiel 0,361 kg CO₂e je kWh Strom. Die Faktoren stammen aus anerkannten Quellen (Umweltbundesamt, britische Regierung DESNZ, IPCC, US-Umweltbehörde EPA).

Beispiel: 100.000 kWh × 0,361 kg CO₂e/kWh = 36.100 kg = 36,1 t CO₂e.

Alle Einzelwerte werden aufsummiert. So entsteht die Gesamtbilanz.

## 3. Die drei Scopes

Emissionen werden in drei Gruppen eingeteilt:

| Scope | Bedeutung | Beispiele im Lehrfall |
|---|---|---|
| Scope 1 | Direkt selbst verbrannt oder freigesetzt | Erdgasheizung, Diesel der Dienstfahrzeuge, Kältemittelverluste |
| Scope 2 | Eingekaufte Energie | Strom, Fernwärme |
| Scope 3 | Alles in der Lieferkette und im Umfeld | Einkauf, Geschäftsreisen, Pendeln, Abfall, Beteiligungen |

Scope 2 wird **zweimal** gerechnet, weil der Standard das verlangt:

- **Location-based (LB)**: mit dem durchschnittlichen deutschen Strommix.
- **Market-based (MB)**: mit dem Strom, den die Hochschule vertraglich kauft. Fehlt ein Nachweis für Ökostrom, gilt der sogenannte Residualmix. Er ist höher, weil der Ökostrom anderen Kunden zugerechnet ist.

LB und MB werden getrennt berichtet und nie addiert.

## 4. Vorgehen Schritt für Schritt

| Schritt | Frage | Ergebnis | Datei |
|---|---|---|---|
| 1 Grenze festlegen | Welche Gesellschaften und Gebäude gehören zur Bilanz? | Ansatz "Operational Control": was die Hochschule betreibt, zählt voll | `Arbeit/01_Boundary/` |
| 2 Belege prüfen | Gehört jede der 96 Rechnungen wirklich zur Hochschule und zu 2024? | Jeder Beleg ist einbezogen, teilweise einbezogen oder begründet ausgeschlossen | `Arbeit/02_Register/` |
| 3 Daten erfassen | Welche Menge steht auf dem Beleg, in welcher Einheit? | Aktivitätsregister mit Prüfung auf Tippfehler, Dubletten, Stornos | `Arbeit/02_Register/` |
| 4 Lücken schließen | Was fehlt, und wie schätzen wir es? | Jede Schätzung als Annahme (AN) dokumentiert | Register, `Obsidian/03_Annahmen/` |
| 5 Faktoren wählen | Welcher Faktor passt zu jeder Aktivität? | Faktorregister mit Quelle, Jahr und Einheit | `Arbeit/03_Modell/Quellen/` |
| 6 Rechnen | Aktivität × Faktor, summiert nach Scope und Kategorie | Rechenmodell in Excel, nur Formeln | `Arbeit/03_Modell/` |
| 7 Prüfen | Stimmt jeder Wert mit dem Beleg überein? | Vier-Augen-Prüfung und Prüfprotokoll | `Arbeit/03_Modell/` |

## 5. Wichtige Entscheidungen in Kürze

- **Bilanzjahr 2024** (D-201).
- **Joint Venture und Innovation Transfer GmbH** gehören nicht zur eigenen Bilanz. Sie erscheinen in Scope 3 als Beteiligung (Kategorie 3.15).
- **Vermietete Fläche im Innovationshaus** erscheint in Scope 3 als vermietete Sachanlage (3.13).
- **Angemieteter Standort Hafenstraße 21** zählt voll, weil die Hochschule ihn betreibt.
- **Treibhauspotenziale** nach IPCC AR6 für eigene Umrechnungen. Fremde Faktoren, die noch AR5 nutzen, bleiben unverändert und sind als Einschränkung benannt (D-205).
- **Scope-3-Kategorien 3.9 bis 3.12 und 3.14** sind nicht anwendbar (D-210).
- **Market-based ohne Lieferantenfaktor**: Residualmix AIB 2024 (D-214).
- **Brutto bleibt Brutto**: keine Verrechnung mit Kompensation oder Zertifikaten.

Jede Entscheidung hat eine Kennung (D-Nummer) und ist im Obsidian-Vault unter `Obsidian/02_Entscheidungen/` begründet.

## 6. Zwischenergebnis (Entwurf, Rechenmodell v3, Stand 07.12.2026)

| Bereich | LB (t CO₂e) | MB (t CO₂e) |
|---|---|---|
| Scope 1 | 14,6 | 14,6 |
| Scope 2 | 690,1 | 1.001,6 |
| Scope 3 | 730,0 | 730,0 |
| **Gesamt** | **1.434,7** | **1.746,3** |

Größte Positionen (LB): Strom rund 518 t, Pendeln rund 196 t, Wärme rund 172 t, Beteiligungen rund 141 t, Dienstleistungen rund 118 t.

Kennzahlen (LB): rund 4,5 t CO₂e je Beschäftigte (320, nur Kernhochschule) und 0,33 t CO₂e je Studierende (4.350).

Diese Zahlen sind **vorläufig**. Der MB-Wert hängt an D-216: Herkunftsnachweise für Ökostrom bei G-10 und B-01 werden anerkannt. Diese Lesart ist noch zu bestätigen.

## 7. Offene Punkte

- **Herkunftsnachweise (D-216)**: Anerkennung im MB noch zu bestätigen.
- **Beleg B-01**: Der Stromverbrauch ist zehnmal so hoch wie im Vorjahr. Im Basisfall bleibt der Belegwert (D-212). Der korrigierte Wert läuft als Sensitivität über einen Schalter im Modell.
- **Fehlende Daten**: Wärme Turmstraße 8, Wasser an einzelnen Standorten, Sonderabfälle der Forschungs-GmbH, Exklusivfläche Innovationshaus (D-215).
- **Beteiligungen (3.15)**: Die Abgrenzung der Scopes bei W-01 ist noch zu klären (Prüfbefund P-02).
- **Prüfbefunde P-01 bis P-18** aus dem Prüfprotokoll sind abzuarbeiten (`Obsidian/10_Pruefung/`).
- **Abgabetermin** ist noch offen (K-06).
- Datenqualität, Sensitivität, Hotspots, Maßnahmen, Bericht und Präsentation folgen (AP 8 bis AP 11).

## 8. So verfolgt man eine Zahl zurück

Jede Zahl lässt sich bis zum Beleg zurückverfolgen:

1. Im Rechenmodell (Blatt "Berechnung") die Zeile mit der Aktivitäts-ID suchen, zum Beispiel A-2-004.
2. Dort stehen Beleg-ID (zum Beispiel G-06) und Faktor-ID (zum Beispiel F-001).
3. Den Beleg im `Studentenpaket/` öffnen, den Faktor im Faktorregister nachschlagen.
4. Wurde geschätzt, steht dort eine Annahme-ID (AN-Nummer) mit Begründung.

## 9. Abkürzungen

| Kürzel | Bedeutung |
|---|---|
| CO₂e | CO₂-Äquivalent: alle Treibhausgase umgerechnet in die Wirkung von CO₂ |
| LB / MB | Location-based / Market-based (Scope-2-Methoden) |
| AP | Arbeitspaket |
| P1 bis P3 | Gruppenmitglieder (pseudonymisiert) |
| R1 bis R7 | Projektrollen |
| AR5 / AR6 | Fünfter und sechster Sachstandsbericht des IPCC |

## 10. Struktur des Repositorys

| Pfad | Inhalt |
|---|---|
| `00_Kontext_Aufgabenstellung_CCF.md` | Kontext, Methodik und Datenraum der Aufgabe |
| `Studentenpaket/` | Aufgabenstellung v15 und 96 Belege, gegliedert nach Einheit |
| `Datenerfassung CCF1.xlsx` | Excel-Vorlage zur Datenerfassung (Original) |
| `Arbeit/00_*` | Projektplan, Rollen und offene Punkte, Anfragen an Dritte, Decision und Audit Log, Scope-3-Relevanzprüfung, Prüfhilfen, Restarbeiten |
| `Arbeit/01_Boundary/` | Organisationsgrenze (AP 1) |
| `Arbeit/02_Register/` | Beleg- und Aktivitätsregister (AP 2, AP 3) |
| `Arbeit/03_Modell/` | Rechenmodell, Prüfprotokoll und externe Faktorquellen (UBA, DESNZ, AIB, IPCC, TREMOD, EPA, GHG Protocol) |
| `Arbeit/03_Modell/Quellen/` | Emissionsfaktorregister (AP 5) und Übersicht externer Daten |
| `Obsidian/` | Obsidian-Vault: Arbeitspakete, Entscheidungen (D), Annahmen (AN), Klärungspunkte (K), Einheiten, Faktoren (F), Quellen (Q), Rollen, Belege, Prüfbefunde (P) |
| `Obsidian/_build/` | Skript `vault_build.py`, das den Vault aus den Registern erzeugt |
| `.obsidian/` | Minimale Vault-Einstellungen |

## 11. ID-System

| Objekt | Format | Beispiel |
|---|---|---|
| Beleg | vorgegeben | G-12 |
| Aktivitätszeile | A-<Scope>-<Nr.> | A-2-004 |
| Emissionsfaktor | F-<Nr.> | F-017 |
| Entscheidung | D-<Nr.> | D-003 |
| Annahme oder Proxy | AN-<Nr.> | AN-008 |
| Offener Punkt | K-<Nr.> | K-01 |

## 12. Nutzung

- Vault öffnen: Repository-Ordner in Obsidian als Vault öffnen, Einstieg `Obsidian/00_Start.md`.
- Vault neu erzeugen: `python3 -m pip install openpyxl python-docx`, dann `python3 Obsidian/_build/vault_build.py "$PWD"`.
- Dateinamen folgen `<Nr>_<Inhalt>_v<Version>_<JJJJ-MM-TT>`. Im Repository liegt jeweils nur die gültige Version.

## 13. Nicht enthalten

Ältere Versionen (`Arbeit/99_Archiv`), Obsidian-Workspace-Dateien, Dubletten, Kick-off-Folien der Lehrveranstaltung und personenbezogene Daten.

## 14. Externe Quellen

Die PDFs und Datensätze unter `Arbeit/03_Modell/` sind öffentlich zugängliche Veröffentlichungen der jeweiligen Herausgeber und unterliegen deren Nutzungsbedingungen. Sie liegen hier nur zur Nachvollziehbarkeit der Faktorwahl.
