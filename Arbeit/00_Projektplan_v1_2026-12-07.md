# Projektplan CCF HWG Ludwigshafen 2024

> Stand: 07.12.2026, Woche 9 von 12 (Kick-off 12.10.2026)
> Grundlage: Kontextdatei, Projektanweisung, Studentenpaket (96 Belege), Kick-off-Folien, `Datenerfassung CCF1.xlsx`
> Abgabetermin offen (K-06). Annahme bis zur Klärung: Defense in Woche 12, also T ≈ 28.12.2026 oder früher. Alle Termine relativ zu T.

---

## 1. Ziel

Belegbasiertes, prüfbares Bruttoinventar der HWG für 2024 nach GHG Protocol. Abgabepaket A1 bis A7 als ein konsistentes System: Register, Modell, Decision Log, Bericht, Präsentation.

Bewertung: Methode 35 %, Nachvollziehbarkeit 25 %, Reflexion 20 %, Defense 20 %. Die Höhe des Ergebnisses zählt nicht.

---

## 2. Phasen

| Phase | AP | Zeitraum | Inhalt | Output | Abnahme |
|---|---|---|---|---|---|
| 1 Klärung | AP 0 | T−21 bis T−20 | Rollen besetzen; `Arbeit/` anlegen; K-01 bis K-07 bewerten; E-Mail an Lehrperson (Bilanzjahr, Termin, Einheitenkreis) | Rollentabelle, Liste offener Punkte, E-Mail | Anfrage verschickt |
| 2 Boundary | AP 1 | T−20 bis T−19 | Einheitenliste inkl. Innovation Transfer GmbH und vermieteter Fläche; FC und OC je Einheit aus Governance-Belegen; Ansatz wählen; Scope-3-Folgen (3.8, 3.13, 3.15) | Boundary-Tabelle, D-001 ff. | Jede Einheit mit Quote, Begründung, Beleg |
| 3 Belege | AP 2 | T−19 bis T−15 | 96 Belege nach P1 bis P7; Empfänger, Vertrag, Zeitraum; Fallen markieren (Stornos, 2025er Leistung, Privatausgaben, Fremdanteile) | Belegregister | 96/96 mit Entscheidung, jeder Ausschluss mit D-ID |
| 4 Aktivitätsdaten | AP 3 | T−17 bis T−13 | Werte extrahieren, plausibilisieren, abgrenzen, in Vorlagenkopie übertragen; 3.8, 3.10, 3.14 strukturieren oder Nichtanwendbarkeit begründen | Aktivitätsregister, befüllte Vorlage | Jede Zeile mit A-ID, Beleg-ID, Einheit |
| 5 Lücken und Faktoren | AP 4, AP 5 | T−15 bis T−11 | Hochrechnungen und Proxys (Wärme saisonal); GWP-Set festlegen; externe Faktoren beschaffen (Abschnitt 3) | Annahmen AN-xxx, Faktorregister | Jeder Faktor mit Quelle, Version, Jahr, Systemgrenze |
| 6 Modell und Prüfung | AP 6, AP 7 | T−11 bis T−8 | Rechenmodell mit Formeln; LB und MB getrennt; Vier-Augen-Prüfung; Rückverfolgungstest an drei Werten | Rechenmodell, Prüfprotokoll | 100 % geprüft, 20 % nachgerechnet |
| 7 Auswertung | AP 8, AP 9 | T−8 bis T−6 | Pedigree-Matrix; Sensitivität Top 5 und Proxys; Hotspots; Intensitäten; Maßnahmenansätze | Qualitätsmatrix, Sensitivitätstabelle, Grafiken | Top 5 mit Sensitivität |
| 8 Bericht und Defense | AP 10, AP 11 | T−6 bis T−1 | Bericht nach 13-Punkte-Gliederung; 10-Minuten-Präsentation; Fragenkatalog; Probelauf | A6, A7 | Konsistenzprüfung C12, Probelauf < 10 min |

Kritischer Pfad: Phase 2, 3, 4, 6. Phase 5 läuft parallel zu Phase 4, sobald die Aktivitätsarten feststehen.

---

## 3. Externe Datensätze und Dokumente

Der Datenraum enthält nur Aktivitätsdaten. Die Excel-Vorlage enthält keine Faktoren. Alle Emissionsfaktoren und methodischen Referenzen müssen extern beschafft werden.

### 3.1 Standards und Methodik (Pflicht, Quellenverzeichnis)

| Nr. | Dokument | Zweck |
|---|---|---|
| X1 | GHG Protocol Corporate Standard (rev. ed.) | Boundary, Scopes, Prinzipien |
| X2 | GHG Protocol Scope 2 Guidance | LB/MB, Qualitätskriterien, Residualmix |
| X3 | GHG Protocol Scope 3 Standard und Technical Guidance for Calculating Scope 3 Emissions | 15 Kategorien, Methoden je Kategorie, Ausschlüsse |
| X4 | IPCC AR6 WG I, Kapitel 7, Tabelle 7.SM.7 | GWP100 für CO₂, CH₄ (fossil/biogen), N₂O, Kältemittel (K-07) |
| X5 | optional ISO 14064-1:2018 | Alternativer Rahmen, nur für Abgrenzung |

### 3.2 Emissionsfaktoren

| Nr. | Quelle | Aktivität und Belege | Hinweis |
|---|---|---|---|
| F1 | UBA, Entwicklung der spezifischen THG-Emissionen des deutschen Strommix (aktuelle CC-Ausgabe 2026) und UBA-Seite „CO₂-Emissionen pro Kilowattstunde Strom 2024“ | Scope 2 LB: B-01, C-05, D-04, G-06, G-10, G-12, G-15, G-17, G-01, E-04 | Bezugsjahr 2024, Inlandsverbrauch, Vorkette getrennt ausweisen |
| F2 | AIB European Residual Mix 2024 (Final, 11.08.2025) | Scope 2 MB ohne zulässigen Nachweis | Deutschland-Wert; nur CO₂ direkt, Annahme dokumentieren |
| F3 | Stromkennzeichnung der jeweiligen Lieferanten 2024 (§ 42 EnWG) | Scope 2 MB mit Lieferantenfaktor | Nur verwenden, wenn Qualitätskriterien X2 erfüllt; sonst F2 |
| F4 | Fernwärme-Lieferant: Bescheinigung nach AGFW FW 309-6 (CO₂-Faktor) | G-03, G-19 Wärme A+B und C | Fehlt voraussichtlich im Datenraum; sonst UBA/GEG-Pauschalwert als Proxy |
| F5 | UBA CO₂-Emissionsfaktoren für fossile Brennstoffe oder BAFA Informationsblatt CO₂-Faktoren | Scope 1 Erdgas, Diesel, Benzin: B-04, C-07, D-06, B-06, G-05, E-02 | Heizwert oder Brennwert prüfen |
| F6 | DESNZ/DEFRA GHG Conversion Factors 2024 (Vergleich 2025) | WTT-Vorketten 3.3; Flug, Bahn, Pkw, Taxi, Hotel (3.6); Abfall und Abwasser (3.5); Trinkwasser | Flug mit und ohne RF-Faktor als D-ID entscheiden; UK-Faktoren für DE begründen |
| F7 | UBA TREMOD, Emissionsdaten Vergleich der Verkehrsmittel im Personenverkehr | Bahn, Pkw, ÖPNV: W-03, G-22, W-15, H-06, D-02 | Deutsche Alternative zu F6 |
| F8 | EEIO-Datenbank (EXIOBASE 3 oder USEEIO v2) | Spend-based 3.1, 3.2, 3.4: H-01, H-04, H-08, H-10, W-05, W-07, W-20 u. a. | Preisbasisjahr, Währung, Deflator dokumentieren |
| F9 | Destatis Verbraucher- oder Erzeugerpreisindex, EZB-Wechselkurse 2024 | Deflationierung und Umrechnung für F8 | Nur bei spend-based |
| F10 | Hersteller-PCF (Dell, HP, Lenovo u. a.) | IT, Server, Medientechnik: H-01, W-04, W-08, C-06, H-07 | Alternative zu F8, wenn Modell bekannt |
| F11 | DWD-Gradtagzahlen 2024, Station Mannheim | Saisonale Hochrechnung Wärme (AP 4) | Nur falls Wärmemonate fehlen |

### 3.3 Fehlende Primärinformationen (Lehrperson fragen)

| Nr. | Frage | Bezug |
|---|---|---|
| L1 | Bilanzjahr 2024 bestätigen | K-01 |
| L2 | Abgabetermin Bericht und Defense | K-06 |
| L3 | Liegen Stromkennzeichnung und Fernwärmefaktor der Lieferanten vor, oder ist Proxy erwartet? | F3, F4 |
| L4 | Ist ecoinvent über die Hochschullizenz nutzbar? | Folie 54 nennt ecoinvent |
| L5 | Studierendenmobilität im Inventar oder nur nachrichtlich? | 3.7, Folie 69 |

---

## 4. Ablage

`Arbeit/01_Boundary`, `02_Register`, `03_Modell`, `04_Bericht`, `05_Praesentation`, `99_Archiv` im Drive-Ordner. Studentenpaket und Vorlage bleiben unverändert (G10). Externe Faktorquellen als PDF oder XLSX mit Abrufdatum unter `03_Modell/Quellen`.

---

## Zusammenfassung

| Aspekt | Festlegung |
|---|---|
| Phasen | 8, von Klärung bis Defense |
| Kritischer Pfad | Boundary, Belegscreening, Aktivitätsregister, Modell und Prüfung |
| Externe Quellen | 5 Standards, 11 Faktorquellen |
| Größte Datenlücken | Fernwärmefaktor, Stromkennzeichnung, Preisbasis für spend-based |
| Sofort | Termin klären, `Arbeit/` anlegen, AP 1 starten |
