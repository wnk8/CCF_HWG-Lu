# Kontext und Aufgabenstellung: Corporate Carbon Footprint HWG Ludwigshafen

> Modul: BNM572 Ausgewählte Nachhaltigkeitsthemen, Teilmodul CCF, WiSe 2026/27
> Quellen: `Studentenpaket/00_Aufgabenstellung_CCF_HWG_v15.pdf` (Version 15, Oktober 2026), Kick-off-Folien vom 12.10.2026, Excel-Vorlage `Datenerfassung CCF1.xlsx`, Strukturbelege W-13, W-17, H-12, H-15
> Zweck: Ausgangslage für einen Neustart. Bisherige Bearbeitungsstände sind hier bewusst nicht enthalten.
> Rangfolge bei Widersprüchen: Aufgabenstellung v15 vor Kick-off-Folien vor Excel-Vorlage.

---

## 1. Auftrag in einem Satz

Erstellt bis Dezember eine nachvollziehbare, belegbasierte Treibhausgasbilanz (Organisationsinventar) der HWG Ludwigshafen nach GHG Protocol Corporate Standard. Leitprinzip der Folien: Boundary zuerst, dann rechnen. Die Qualität der Begründung zählt genauso wie das Rechenergebnis.

| Parameter | Vorgabe | Quelle |
|---|---|---|
| Bilanzobjekt | Organisation (CCF), kein PCF, keine Projektbilanz | Folie 7, 9 |
| Bilanzjahr | 2024 | v15, Belege |
| Fallcharakter | Fiktiver Lehrfall; reale historische HWG-Daten als Größenanker, ergänzt um synthetische Lehrfalldaten | v15, Folie 62, 63 |
| Standard | GHG Protocol Corporate Standard, Scope 2 Guidance, Scope 3 Standard (alternativ ISO 14064-1 als Rahmen genannt) | Folie 12, 25, 26 |
| Umfang | Scope 1 und 2 vollständig, relevante Scope-3-Kategorien | v15 Punkt 4, Folie 63 |
| Ergebnis | Bruttoinventar in t CO₂e pro Jahr; Scope 2 location-based und market-based getrennt | Folie 7, 31, 43 |
| Rechtlicher Rahmen | CSRD und ESRS nur Kontext. Die HWG bilanziert freiwillig; die rechtliche Betroffenheit ist nicht Gegenstand | Folie 13, 29 |

---

## 2. Die sieben Arbeitsschritte der Aufgabenstellung v15

### 2.1 Organisationsgrenze festlegen

- Vor der Berechnung die organisatorische Bilanzgrenze bestimmen.
- Konsolidierungsansatz wählen und begründen: Equity Share, Financial Control oder Operational Control.
- Den Ansatz konsistent anwenden auf Kernhochschule, Beteiligungen, Joint Venture und Leasingkonstellationen.

### 2.2 Datenraum und Belegzugehörigkeit prüfen

- Den vollständigen Datenraum sichten.
- Nicht nur Dokumenttyp und Entity-Ordner prüfen, sondern auch Rechnungsempfänger, Vertragsbezug und Leistungszeitraum.
- Nicht jede abgelegte Rechnung gehört zur berichtenden Organisation oder zum Bilanzjahr.

### 2.3 Aktivitätsdaten erfassen und plausibilisieren

- Ein nachvollziehbares Aktivitätsdatenregister erstellen.
- Prüfen: Einheiten, Dezimalstellen, Zähler- und Verbrauchswerte, Vorjahresvergleiche, Korrekturen, Gutschriften, Stornos.
- Auffällige Werte nicht ungeprüft ins Modell übernehmen.

### 2.4 Berechnen

- Scope 1, Scope 2 und die relevanten Scope-3-Kategorien berechnen.
- Emissionsfaktoren methodisch begründen und mit Quelle dokumentieren.

### 2.5 Fehlende Daten, Schätzungen und Proxys

- Bei fehlenden Informationen oder abweichenden Zeiträumen: sachgerechte Hochrechnung, Proxy oder dokumentierte Annahme.
- Methode und Unsicherheit begründen.

### 2.6 Audit Trail und Vier-Augen-Prinzip

- Jeder ins Modell übertragene Wert wird von einer zweiten Person gegen den Ausgangsbeleg geprüft.
- Ein Dritter muss vom Ergebnis bis zu Dokument, Faktor und gegebenenfalls Annahme zurückverfolgen können.

### 2.7 KI-Nutzung

- Erlaubt zur Unterstützung bei Strukturierung, Extraktion und Plausibilisierung.
- Relevante Nutzung dokumentieren.
- Zahlen, Quellen, Klassifizierungen und Übertragungen unabhängig verifizieren.

---

## 3. Organisationsstruktur des Lehrfalls

### 3.1 Einheiten

| Einheit | Beteiligung | Kontrollstatus laut Folie 62 | Belegpräfix | Ordner |
|---|---|---|---|---|
| HWG Kernhochschule | Hauptfall | | G, H, W | `HWG_Kernhochschule` |
| HWG Service GmbH | 100 % | FC ja, OC ja | B | `HWG_Service_GmbH` |
| Forschungs-GmbH | 60 % | FC offen, OC ja (zu prüfen) | C | `Forschungs-GmbH` |
| Campus Joint Venture | 30 % | FC und OC offen, Vertrag maßgeblich | D | `Campus_Joint_Venture` |
| Leasingobjekt Hafenstraße 21 (angemieteter externer Standort) | 0 % Eigentum | OC gegebenenfalls bei HWG | E | `Leasingobjekt_externer_Standort` |
| Innovation Transfer GmbH | 15 % | nicht auf Folie 62 | | nur in W-17, H-19, W-09 |
| Vermietete HWG-Fläche, Innovationshaus Hafenstraße 3 | HWG als Vermieterin | nicht auf Folie 62 | | nur in W-13, H-11, W-14, W-18 |

Hinweise der Folie 62:

- Die Hochschule bleibt der Hauptfall. Beteiligungen und Leasing dienen der Übung der Konsolidierungsansätze.
- Der Kontrollstatus ist Teil der Aufgabe. Die Beteiligungsquote allein entscheidet weder über Financial noch über Operational Control.

### 3.2 Standorte der Kernhochschule

Folie 62 und W-13 nennen sechs betrachtete Standorte:

1. Ernst-Boehe-Straße 4
2. Gebäude A+B
3. Gebäude C
4. Rheinpromenade 12
5. Maxstraße 29
6. Turmstraße 8

Präzisierung durch H-15:

| Standort | Strom | Wärme | Wasser |
|---|---|---|---|
| Campus Ernst-Boehe-Straße 4 | zentrale Stromabrechnung | Gebäude A+B und C mit separaten Belegen | Gebäude A+B und C separat |
| Rheinpromenade 12 | eigener Zähler | elektrisch, im Stromverbrauch enthalten | |
| Maxstraße 29 | eigener Zähler | elektrisch, im Stromverbrauch enthalten | |
| Turmstraße 8 | über Nebenkosten-/Verbrauchsabrechnung | zentrale Wärmeversorgung des Vermieters, kein separater HWG-Wärmemengenzähler | über Nebenkosten-/Verbrauchsabrechnung |

H-15 stellt klar: A+B und C sind Gebäude am Campus Ernst-Boehe-Straße 4, keine eigenständigen Standorte.

### 3.3 Bezugsgrößen

| Größe | Wert | Beleg |
|---|---|---|
| Beschäftigte im Jahresdurchschnitt 2024 | 320 | H-12 |
| Studierende im Bezugssemester | 4.350 | H-12 |

---

## 4. Methodische Vorgaben aus den Kick-off-Folien

### 4.1 Konsolidierungsansätze (Folie 35 bis 37)

| Ansatz | Einbeziehung | Belege für die Entscheidung |
|---|---|---|
| Equity Share | Immer anteilig nach wirtschaftlichem Anteil | Beteiligungsquote |
| Financial Control | Ja: 100 %, Nein: 0 % | Satzung, Gesellschaftervertrag, Budgetrechte, Board- und GF-Rechte |
| Operational Control | Ja: 100 %, Nein: 0 % | Betreibervertrag, Facility-Rechte, HSE- und Umwelt-Policies, Betriebsverantwortung |

Regeln:

- Die drei Ansätze sind Alternativen. Ein globaler Ansatz wird gewählt und konsistent angewandt.
- Financial Control liegt vor, wenn die HWG Finanz- und Geschäftspolitik bestimmen, Budget- und Strategierechte ausüben und Geschäftsführung oder Board maßgeblich bestellen kann.
- Operational Control liegt vor, wenn die HWG volle Autorität über operative Policies hat und den Betrieb tatsächlich steuert. Eigentum ist nicht erforderlich.
- Kein Control bei bloß erheblichem Einfluss, bei Vetorechten als Minderheitenschutz, bei Entscheidungen mit gemeinsamer Zustimmung, bei bloßer Nutzung eines Assets oder wenn nur Empfehlungen möglich sind.
- FC und OC können auseinanderfallen.
- 0 % im gewählten Ansatz bedeutet außerhalb der Boundary. Danach ist zu prüfen, ob die Beziehung Scope-3-Emissionen auslöst (zum Beispiel 3.15 Investitionen).

Beispiele der Folie 36:

| Fall | Equity Share | Financial Control | Operational Control |
|---|---|---|---|
| 60 % Anteil, FC ja, OC nein | 60 % | 100 % | 0 % |
| 20 % Anteil, FC nein, OC ja | 20 % | 0 % | 100 % |

### 4.2 Leasing (Folie 38)

Prüfreihenfolge:

1. Liegt das Asset innerhalb der organisatorischen Grenze?
2. Wer hat die operative Policy-Autorität?
3. Erst danach Scope 1, 2 oder 3 zuordnen.

| Ansatz | Wirkung beim Leasingnehmer |
|---|---|
| Equity Share oder Financial Control | Finance Lease meist innerhalb der Boundary (Brennstoff Scope 1, Strom und Wärme Scope 2); Operating Lease meist außerhalb (Scope 3) |
| Operational Control | Mit operativer Kontrolle: Scope 1 und 2. Ohne: außerhalb der Boundary, Scope-3-Prüfung |

Leasing ist kein Automatismus. Entscheidend sind Ansatz, Lease-Typ und tatsächliche operative Kontrolle.

### 4.3 Scope-Zuordnung (Folie 40, 41, 75)

| Quelle | Scope 1 | Scope 2 | Scope 3 |
|---|---|---|---|
| Erdgasheizung | direkte Verbrennung | | Brennstoffvorkette (3.3) |
| Bezogener Netzstrom | | Erzeugung des Stroms | Vorkette und Netzverluste (3.3) |
| Bezogene Fernwärme | | Erzeugung der Wärme | relevante Vorketten (3.3) |
| Kältemittelverlust | direkte Freisetzung | | vorgelagerte Herstellung |
| Fuhrpark (eigene Fahrzeuge) | Kraftstoff | Ladestrom | |

Entscheidungsbaum: direkt aus kontrollierten Quellen (Scope 1), aus Erzeugung bezogener Energie (Scope 2), sonst Wertschöpfungskette (Scope 3).

### 4.4 Scope 2 (Folie 43)

- Location-based: Verbrauch mal durchschnittlicher Netzfaktor am Verbrauchsort.
- Market-based: Verbrauch mal zulässiger Vertrags- oder Lieferantenfaktor; Qualitätskriterien und Residualmix beachten.
- Beide Werte separat berichten, niemals addieren.

### 4.5 Scope 3 (Folie 44, 69, 80)

- Alle 15 Kategorien prüfen. Ausschlüsse begründen und möglichst quantifizieren. Keine Kategorie wird vorab ausgeschlossen.
- Sieben Gasgruppen berücksichtigen (CO₂, CH₄, N₂O, HFKW, PFKW, SF₆, NF₃).

Startpriorisierung für Hochschulen:

| Priorität | Vorgehen | Kategorien |
|---|---|---|
| A: früh vertiefen | Volumen, Datenlage, Aktivitäten ermitteln | 3.1 Einkauf, 3.2 Kapitalgüter, 3.6 Reisen, 3.7 Pendeln |
| B: systematisch prüfen | Verträge, Grenzen, Doppelzählungen klären | 3.3 Energievorketten, 3.5 Abfall, 3.8 und 3.13 Leasing, 3.15 Investments, 3.4 und 3.9 Transport |
| C: Aktivitäten feststellen | Existieren entsprechende Tätigkeiten? | 3.10 Verarbeitung, 3.11 Nutzung, 3.12 Entsorgung verkaufter Produkte, 3.13 Vermietung, 3.14 Franchises |

Musterzuordnung der Folie 69:

| Quelle | Scope | Methode | Offene Information |
|---|---|---|---|
| Erdgas | 1 | kWh mal Faktor | Gasart, Heizwertbasis, Vorkette |
| Strom | 2 | kWh mal LB- und MB-Faktor | Lieferverträge, Instrumente, Residualmix |
| IT | 3.1 oder 3.2 | Menge oder Ausgaben mal Faktor | Kapitalgut, Produktdaten, Preisjahr |
| Reisen | 3.6 | km je Verkehrsmittel | Verkehrsmittel, Klasse, Auslastung |
| Pendeln | 3.7 | Befragung oder Verkehrsmodell | Personengruppe, Wege, Tage, Rücklauf |
| Abfall | 3.5 | Masse mal Behandlungsfaktor | Material, Entsorgungsweg |

Beschäftigtenpendeln gehört in 3.7. Studierendenmobilität ist gesondert zu begründen und transparent auszuweisen.

### 4.6 Rechenlogik (Folie 49 bis 53)

Grundformel:

$$E_i = A_i \cdot EF_i$$

Bei Faktoren für einzelne Gase:

$$E_i = \sum_{g} A_i \cdot EF_{i,g} \cdot GWP_{100,g}$$

Umrechnung:

$$E\,[\text{t CO}_2\text{e}] = \frac{E\,[\text{kg CO}_2\text{e}]}{1.000}$$

Inventarsumme:

$$E_{\text{gesamt}} = E_{\text{Scope 1}} + E_{\text{Scope 2}} + E_{\text{Scope 3}}$$

Für Scope 2 wird die Summe getrennt nach LB und MB gebildet.

Berechnungsmethoden:

| Methode | Daten | Eignung |
|---|---|---|
| Activity-based | physische Mengen (kWh, l, km, kg) | Scope 1, 2 und viele Scope-3-Positionen |
| Spend-based | Ausgaben in € mal monetärer EEIO-Faktor | Scope-3-Screening; preis- und inflationssensitiv |
| Production-based | Produktionsmenge mal Prozessfaktor | keine allgemeine Scope-3-Methode |

Prüfpunkte vor der Rechnung (Folie 53): Passt der Beleg zum Bilanzjahr? Stimmt Heizwert- oder Brennwertbasis? Welche Gase und welche Systemgrenze enthält der Faktor?

### 4.7 Emissionsfaktoren (Folie 54, 30)

| Kriterium | Typischer Fehler |
|---|---|
| Einheit und Bezugsbasis | Heizwert statt Brennwert |
| Ort, Jahr, Technologie | Globaler Altwert für lokalen Strom |
| Systemgrenze | Doppelzählung der Vorkette |
| THG und GWP | GWP doppelt multipliziert |
| Quelle und Qualität | Proxy ohne Begründung |

Je Faktor dokumentieren: Quelle, Datensatz, Version, Bezugsjahr, Systemgrenze, GWP-Set. Genannte Faktorquellen: UBA, DEFRA/DESNZ, IEA, ecoinvent, Lieferantenangaben. GWP100 nach IPCC AR6 (CO₂ = 1, CH₄ ≈ 28 laut Folie, N₂O = 273). Ein lieferantenspezifischer Wert ist nicht automatisch besser.

### 4.8 Datenlücken und Hochrechnung (Folie 56, 57)

Rangfolge:

1. Primärdaten beschaffen (Zähler, Belege, prüfbare Lieferantenangaben)
2. Teildaten hochrechnen (Abdeckung und Saisonalität prüfen)
3. Proxy oder spend-based (Passung, Systemgrenze, Unsicherheit begründen)
4. Ausschluss nur bei begründeter Unwesentlichkeit

Saisonalität: Fehlen verbrauchsstarke Wintermonate, ist eine lineare Hochrechnung keine neutrale Methode.

$$\hat{A}_{\text{Jahr}} = A_{\text{gemessen}} \cdot \frac{12}{n_{\text{Monate}}}$$

Diese Formel verzerrt bei Heizenergie. Stattdessen Monats- oder Witterungsprofil nutzen, etwa Heizgradtage oder belastbare Vorjahresmonate.

### 4.9 Allokation (Folie 55)

Gemeinsam genutzte Quellen werden genau einmal verteilt:

$$E_{\text{HWG}} = E_{\text{gesamt}} \cdot s_{\text{HWG}}$$

Schlüssel (Masse, Nutzung, Marktwert) sind Alternativen. Schlüssel wählen, begründen, Sensitivität zeigen.

### 4.10 Datenqualität und Unsicherheit (Folie 58 bis 60)

Pedigree-Matrix mit fünf Dimensionen, Skala 1 (gute Passung) bis 5 (grobe Näherung):

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Technologie | identisch | verwandt | andere |
| Zeit | aktuell, repräsentativ | älter, Änderungen begrenzt | veraltet |
| Geografie | passende Region | vergleichbare Region | unpassender globaler Durchschnitt |
| Vollständigkeit | vollständig | teilweise | lückenhaft, unbekannt |
| Verlässlichkeit | gemessen, verifiziert | teilweise belegt | unbelegte Annahme |

- Schwellen vorab definieren und konsistent anwenden.
- Jede Dimension separat ausweisen; ein Durchschnitt kann Schwächen verdecken.
- Unsicherheitsquellen: Parameter, Szenario, Modell.
- Ergebnisse ohne Scheingenauigkeit runden (250 t statt 250,37 t).

### 4.11 Begriffstrennung (Folie 31, 48)

Inventar, Ziel, Maßnahme und Claim sind getrennt auszuweisen. Credits, Removals, Kompensation und vermiedene Emissionen verändern das Bruttoinventar nicht.

### 4.12 Bilanzierungsprinzipien (Folie 33)

Relevanz, Vollständigkeit, Konsistenz, Transparenz, Genauigkeit.

---

## 5. Pflichtprüfung je Beleg (Folie 63)

| Nr. | Prüfpunkt |
|---|---|
| P1 | Organisatorische Grenze und Entity |
| P2 | Bilanz- und Leistungszeitraum |
| P3 | Aktivitätswert und Einheit |
| P4 | Gutschriften, Stornos, Nachberechnungen, Korrekturen |
| P5 | Fremdanteile und Doppelzählungen |
| P6 | Scope und Scope-3-Kategorie |
| P7 | Datenqualität und Annahmen |

Folie 64 weist ausdrücklich darauf hin: Im Datenraum wurden bewusst Herausforderungen eingebaut.

---

## 6. Datenraum (Studentenpaket)

96 Belege plus Aufgabenstellung. Die Zuordnung zum Ordner sagt nichts über die tatsächliche Zugehörigkeit zur Bilanz (v15 Punkt 2).

### 6.1 HWG Service GmbH (B, 8 Belege)

| ID | Titel |
|---|---|
| B-01 | Strom Service GmbH |
| B-02 | Dienstreisen Service GmbH |
| B-03 | Governance Service GmbH |
| B-04 | Gas Service GmbH |
| B-05 | Abfallmengen Service GmbH 2024 |
| B-06 | Diesel Diensttransporter Service GmbH |
| B-07 | Reinigungs- und Betriebsmittel Service GmbH |
| B-08 | Ergonomischer Bürostuhl und Monitorarm |

### 6.2 Forschungs-GmbH (C, 8 Belege)

| ID | Titel |
|---|---|
| C-01 | Kältemittelwartung Forschungs-GmbH |
| C-02 | Abfallmengen Forschungs-GmbH 2024 |
| C-03 | Konferenz- und Forschungsreisen |
| C-04 | Governance Forschungs-GmbH |
| C-05 | Strom Forschungs-GmbH |
| C-06 | Laboranalysegerät Forschungs-GmbH |
| C-07 | Erdgas Not-/Spitzenlastheizung Forschungs-GmbH |
| C-08 | Notebook-Dockingstation und Headset |

### 6.3 Campus Joint Venture (D, 7 Belege)

| ID | Titel |
|---|---|
| D-01 | Governance Campus JV |
| D-02 | Pendeldaten Campus JV |
| D-03 | Abfallmengen Campus JV 2024 |
| D-04 | Strom Campus JV |
| D-05 | Facility- und Reinigungsleistungen Campus JV |
| D-06 | Erdgas Campus Joint Venture |
| D-07 | Hotelaufenthalt Köln, Wochenende |

### 6.4 Leasingobjekt Hafenstraße 21 (E, 8 Belege)

| ID | Titel |
|---|---|
| E-01 | Mietvertrag externer Standort Hafenstraße 21 |
| E-02 | Notstromaggregat Hafenstraße 21 |
| E-03 | Reinigung angemieteter Standort |
| E-04 | Nebenkostenabrechnung Hafenstraße 21 |
| E-05 | Dienstreisen Mitarbeitende Hafenstraße 21 |
| E-06 | Betriebsrechte Hafenstraße 21 |
| E-07 | Abfallmengen Hafenstraße 21, HWG-Mietfläche |
| E-08 | Umzugsservice Privathaushalt |

### 6.5 Kernhochschule, Verbrauchs- und Betriebsbelege (G, 23 Belege)

| ID | Titel |
|---|---|
| G-01 | Ladestrom Dienstfahrzeug, Jahresauszug |
| G-02 | Toner und Tintenpatronen |
| G-03 | Wärmeabrechnung Gebäude A+B |
| G-04 | Papier-/Pappeentsorgung |
| G-05 | Kraftstoff-Sammelabrechnung Dienstfahrzeuge |
| G-06 | Stromabrechnung Rheinpromenade 12 |
| G-07 | Flugreisen Sammelabrechnung |
| G-08 | Kopierpapier A4, Sammelbestellung |
| G-09 | Abwasserabrechnung Turmstraße 8 |
| G-10 | Stromabrechnung Maxstraße 29 |
| G-11 | Abwasserabrechnung Gebäude C |
| G-12 | Stromabrechnung Ernst-Boehe-Straße 4 |
| G-13 | Hotelübernachtungen |
| G-14 | Restmüllentsorgung |
| G-15 | Stromabrechnung Turmstraße 8 |
| G-16 | Trinkwasserabrechnung Turmstraße 8 |
| G-17 | Stromabrechnung Rheinpromenade 12 |
| G-18 | Interne Wasserzusammenstellung, zusätzlicher Toolposten |
| G-19 | Wärmeabrechnung Gebäude C |
| G-20 | Abwasserabrechnung Gebäude A+B |
| G-21 | Trinkwasserabrechnung Gebäude C |
| G-22 | Dienstreisen Privat-Pkw |
| G-23 | Trinkwasserabrechnung Gebäude A+B |

### 6.6 Kernhochschule, Einkauf, Struktur und Sonderfälle (H, 21 Belege)

| ID | Titel |
|---|---|
| H-01 | IT-Beschaffung und Softwarepaket |
| H-02 | Elektroschrott |
| H-03 | Beteiligungsunterlagen, Datenbestand 2024 |
| H-04 | Versicherungen, Verbandsbeiträge und Gebühren |
| H-05 | Private Wochenendreise, vollständig rückerstattet |
| H-06 | Mobilitätsdaten, ältere Befragung als mögliche Näherung |
| H-07 | Analysegerät für Lehr-/Forschungslabor |
| H-08 | Unternehmensberatung und Gutachten |
| H-09 | Datenschutzgerechte Aktenvernichtung |
| H-10 | Sicherheitsdienst, Jahresrechnung |
| H-11 | Vermietete HWG-Fläche, Innovationshaus Hafenstraße 3 |
| H-12 | Beschäftigten- und Studierendenzahlen |
| H-13 | Jahresabrechnung Büromaterial |
| H-14 | Spedition Lernzentrum-Mobiliar |
| H-15 | Standortliste für den Lehrfall |
| H-16 | Kleinmengen Labor-Sonderabfall |
| H-17 | Software-Supportvertrag 2025 |
| H-18 | Mobiliar Projekt Lernzentrum |
| H-19 | Beteiligungsrechte Innovation Transfer GmbH |
| H-20 | Porto- und Kurierleistungen |
| H-21 | Jahresmeldung Kälte- und Wärmeerzeugungsanlagen 2024 |

### 6.7 Kernhochschule, weitere Belege (W, 21 Belege)

| ID | Titel |
|---|---|
| W-01 | Emissionsstatement Campus Joint Venture |
| W-02 | Wartung Lüftung und Haustechnik |
| W-03 | Bahnreisen |
| W-04 | Server- und Speicherinfrastruktur |
| W-05 | Gebäudereinigung, Jahresabrechnung |
| W-06 | Klärung Reisebuchungen |
| W-07 | Marketing-Agentur und Drucksachen |
| W-08 | Hörsaal- und Medientechnik |
| W-09 | Emissionen Innovation Transfer GmbH |
| W-10 | Taxi und Mietwagen |
| W-11 | Abgleich Tankkarten und Controlling |
| W-12 | Whiteboards, Bestellung vollständig storniert |
| W-13 | Organisationsstruktur und Lehrfall-Entities |
| W-14 | Zuständigkeiten vermietete Fläche, Innovationshaus |
| W-15 | Mobilitätsbefragung Beschäftigte, Auszug 2021 |
| W-16 | Spedition Laborausstattung |
| W-17 | Beteiligungsregister Lehrfall |
| W-18 | Energieverbrauch vermietete Fläche |
| W-19 | Kaution Veranstaltungsfläche |
| W-20 | Sachkontenauszug 2024, ausgewählte Kostenarten |
| W-21 | Expressfracht Server-Racks |

### 6.8 Strukturbelege für die Boundary

| Thema | Belege |
|---|---|
| Organisationsstruktur und Beteiligungen | W-13, W-17, H-03 |
| Governance je Einheit | B-03, C-04, D-01, H-19 |
| Leasingobjekt | E-01, E-06 |
| Vermietete Fläche | H-11, W-14, W-18 |
| Standorte und Bezugsgrößen | H-15, H-12 |

---

## 7. Excel-Vorlage `Datenerfassung CCF1.xlsx`

Die Vorlage ist ein reines Dateneingabesheet (Aktivitätsdaten). Sie enthält keine Emissionsfaktoren und keine Emissionsberechnung.

### 7.1 Blattstruktur

| Blatt | Inhalt | Relevanzhinweis der Vorlage |
|---|---|---|
| Anleitung | Grundinformationen: Gesellschaften, Säule, Erfassungsjahr | |
| 1 Stationäre Verbrennung | Scope 1 | hoch |
| 1 Mobile Verbrennung (Fuhrpark) | Scope 1 | hoch |
| 1 Kältemittel | Scope 1 | relevant |
| 2 Eingekaufter Strom stationär | Scope 2, mit Spalte für spezifischen Faktor in g CO₂/kWh | hoch |
| 2 Eingekaufter Strom Fuhrpark | Scope 2 | relevant |
| 2 Eingekaufte Wärme & Kälte | Scope 2 | hoch |
| 3.1 Eingekauf. Güter_Waren | Scope 3.1 | hoch |
| 3.1 Eingekauf. Dienstleistungen | Scope 3.1 | relevant |
| 3.2 Kapitalgüter | Scope 3.2 | relevant |
| 3.3 Brennstoff- u. energieb. | keine Eingabe, Ableitung aus Scope 1 und 2 | |
| 3.4 Transport und Verteilung | Scope 3.4 | relevant |
| 3.5 Abfall | Scope 3.5, Feststoffe in kg, Abwasser in m³ | ergänzend |
| 3.6 Geschäftsreisen (Flüge, Zug, PKW, Hotel) | Scope 3.6, vier Blätter | ergänzend |
| 3.7 Pendeln Mitarbeitende + HO | Scope 3.7, Option 1 detailliert, Option 2 über FTE und Homeoffice-Quote | ergänzend |
| 3.8 Angem. o. geleaste Sachanl. | nur Überschrift, keine Eingabestruktur | |
| 3.9 Nachge. Transport & Vert. | Scope 3.9 | relevant |
| 3.10 Verarb. verk. Produkte | nur Überschrift, keine Eingabestruktur | |
| 3.11 Nutzung der verk. Produkte | Scope 3.11 | ergänzend |
| 3.12 End-of-Life | Scope 3.12 | relevant |
| 3.13 Verm. od. verl. Sachanlage | Scope 3.13 | ergänzend |
| 3.14 Franchise | nur Überschrift, keine Eingabestruktur | |
| 3.15 Investitionen | Scope 3.15, gilt bei fehlender FC und OC | hoch |
| IATA Codes, Dropdowns | Hilfsblätter | |

### 7.2 Standardspalten der Eingabezeilen

Scope, Kategorie, Berichtseinheit, (Tochter-)Gesellschaft, Organisationseinheit, Standort, Adresse, Energieträger bzw. Art, Verbrauch bzw. Menge, Einheit, Datengenauigkeit, Kommentar zur Schätzung oder Annahme, Datenquelle und Nachweis, Kommentar.

### 7.3 Farbcode

| Farbe | Bedeutung |
|---|---|
| Hellblau | Eingabe von Zahlen oder Text |
| Hellgelb | Dropdown-Auswahl |
| Weiß | nicht bearbeiten |

### 7.4 Bekannte Mängel der Vorlage

- Mehrere Zellen zeigen `#REF!` (unter anderem Querverweise in Scope-2-Blättern, 3.4 und 3.13).
- Im Blatt 3.1 Güter_Waren steht in Spalte XEQ eine isolierte Formel `=SUM(A52:XEP52)`.
- Die Blätter 3.3, 3.8, 3.10 und 3.14 haben keine Eingabestruktur.

---

## 8. Abgabepaket

| Nr. | Bestandteil | Inhalt |
|---|---|---|
| A1 | Boundary-Entscheidung | Ansatz, Begründung, Anwendung auf alle Einheiten |
| A2 | Aktivitätsdatenregister | Befülltes Dateneingabesheet mit Belegbezug |
| A3 | Emissionsfaktorregister | Quelle, Version, Bezugsjahr, Systemgrenze, GWP-Set |
| A4 | CCF-Rechenmodell | Einzelrechnungen, Scope-Summen, LB und MB getrennt |
| A5 | Decision/Audit Log | Annahmen, Proxys, Ausschlüsse, Vier-Augen-Prüfung, KI-Nutzung |
| A6 | Projektbericht mit Management Summary | Grenzen, Methode, Konsolidierungsansatz, Ergebnisse, Annahmen, Ausschlüsse, Datenqualität und Unsicherheit, Hotspots, Maßnahmenansätze, Interpretation, Limitationen, Quellenverzeichnis |
| A7 | Abschlusspräsentation | 10 Minuten plus Rückfragen (Defense) |

Konsistenzregel (Folie 71): Jede Kennzahl im Bericht muss im Modell auffindbar und auf Belege zurückführbar sein. Bericht, Modell, Register, Decision Log, Management Summary und Defense bilden ein Paket.

Folie 63 nennt als Bewertungsgrundlage zusätzlich eine "Datenbank". Gemeint ist vermutlich das Daten- und Faktorregister.

---

## 9. KI-Regeln (Folie 64)

| Erlaubt | Pflichten | Nicht zulässig |
|---|---|---|
| Recherche strukturieren | KI-Einsatz im Decision Log offenlegen | KI-Ergebnisse ungeprüft übernehmen |
| Datenlogik prüfen | Prompts und Outputs bei relevanten Entscheidungen sichern | Erfundene Quellen oder Faktoren |
| Formulierungen schärfen | Quellen, Faktoren und übertragene Daten unabhängig prüfen (Vier-Augen-Prinzip Pflicht) | Täuschung über Eigenleistung |
| Excel- und Code-Ideen testen | Keine personenbezogenen oder vertraulichen Daten eingeben | Vertrauliche HWG- oder Belegdaten in öffentliche Tools kopieren |

KI ist Hilfsmittel, kein Autor. Jede Zahl muss über Beleg, Faktorquelle und Rechenweg verteidigbar sein.

---

## 10. Zeitplan (Folie 3, 70)

| Woche | Phase | Zwischenergebnis |
|---|---|---|
| 1 | Kick-off (12.10.2026) | Auftrag verstanden |
| 2 bis 3 | Screening | Boundary, Einheiten- und Quellenregister |
| 4 bis 6 | Datenerhebung | Aktivitätsdatenregister |
| 7 bis 9 | Berechnung | Rechenmodell, Faktorregister |
| 10 bis 11 | Interpretation | Bericht, Hotspots, Maßnahmen |
| 12 | Defense | Präsentation |

Wöchentlich aktualisieren: Datenregister, Decision Log, offene Punkte. Die Wochenzuordnung ist aus der Grafik der Folie 70 abgelesen. Ein konkretes Abgabedatum nennen die Unterlagen nicht; Folie 3 sagt "bis Dezember".

---

## 11. Bewertung (Folie 72)

| Kriterium | Gewicht | Was zählt |
|---|---|---|
| Methodische Korrektheit | 35 % | Begründete Methoden |
| Nachvollziehbarkeit | 25 % | Prüfbare Rechenwege |
| Kritische Reflexion | 20 % | Offengelegte Grenzen |
| Kommunikation und Defense | 20 % | Verständliche Antworten |

Die Größe des errechneten Footprints ist kein Qualitätsmaßstab.

---

## 12. Widersprüche und Klärungsbedarf in den Unterlagen

| ID | Punkt | Fundstellen |
|---|---|---|
| K-01 | Bilanzjahr: v15 und Belege nennen 2024; Folie 39 nennt "Im Seminar: 2025", Folien 7, 30 und 32 verwenden 2025 als Beispiel | v15, Folie 7, 30, 32, 39 |
| K-02 | Standortzahl: Folie 62 und W-13 nennen sechs Standorte, H-15 stellt klar, dass A+B und C Gebäude der Ernst-Boehe-Straße 4 sind | Folie 62, W-13, H-15 |
| K-03 | Innovation Transfer GmbH (15 %) fehlt auf Folie 62, erscheint aber im Beteiligungsregister mit eigenen Belegen | W-17, H-19, W-09 |
| K-04 | Vermietete HWG-Fläche Innovationshaus fehlt auf Folie 62; Zuordnung zu 3.13 oder anderer Behandlung offen | W-13, H-11, W-14, W-18 |
| K-05 | Zuordnung des Leasingobjekts: Folie 62 grafisch nahe der Forschungs-GmbH, Ordner führt es als eigene Einheit | Folie 62, E-01, E-06 |
| K-06 | Kein konkreter Abgabetermin für Bericht und Präsentation | Folie 3, 70 |
| K-07 | Folie 22 nennt GWP100 CH₄ ≈ 28 (AR5-Größenordnung); AR6 weist für fossiles CH₄ 29,8 und für biogenes 27,0 aus. GWP-Set festlegen und dokumentieren | Folie 22 |

---

## Zusammenfassung

| Aspekt | Kern |
|---|---|
| Auftrag | Belegbasierter CCF der HWG für 2024 nach GHG Protocol |
| Erster Schritt | Organisationsgrenze und Konsolidierungsansatz vor jeder Rechnung |
| Umfang | Scope 1 und 2 vollständig, Scope 3 alle 15 Kategorien prüfen |
| Datenraum | 96 Belege in fünf Ordnern, bewusst mit eingebauten Fehlern |
| Vorlage | Excel nur Eingabesheet; Faktoren und Rechnung selbst ergänzen |
| Abgabe | A1 bis A7, ein konsistentes Paket |
| Bewertung | Methode 35 %, Nachvollziehbarkeit 25 %, Reflexion 20 %, Defense 20 % |
| Klärung | K-01 bis K-07, vor allem Bilanzjahr und Einheitenkreis |
