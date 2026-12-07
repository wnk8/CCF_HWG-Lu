---
typ: "index"
tags:
  - "typ/index"
---
# Index Klärungspunkte

K-01 bis K-07 Projektsteuerung, K-08 bis K-12 Boundary, K-101 ff. Register, K-201 ff. Faktorregister.

## Offen (18)

- [[K-06]] Abgabetermin
- [[K-08]] Innovationshaus: Nutzung der übrigen Exklusivflächen (2.240 m² minus 620 m² = 1.620 m²) und Art der 
- [[K-10]] W-01 und W-09: Scope-Abdeckung und Methodik der Emissionsstatements nicht ausgewiesen
- [[K-11]] E-01: Lease-Typ (Finance oder Operating) nicht ausgewiesen
- [[K-12]] Turmstraße 8 und Hafenstraße 21: Wärme aus Vermieteranlage; Turmstraße 8 ohne eigenen Wärmemengenzäh
- [[K-120]] Notstromaggregat: Eigentum Vermieter, Betrieb (Start/Stop) durch HWG. Scope 1 oder 3.8 hängt an AP 1
- [[K-201]] Lieferantenfaktoren Strom (Stromkennzeichnung 2024) fehlen; Lieferanten fiktiv
- [[K-202]] Fernwärmefaktor ThermoRhein (AGFW FW 309-6) fehlt
- [[K-203]] HKN-Nachweis für Ökostrom B-01, G-10 nur als Lieferantenaussage; Zulässigkeit nach Scope 2 Quality C
- [[K-204]] Erdgasrechnungen ohne Angabe Hs oder Hi; Annahme Brennwertbasis (entspricht K-113 im Register)
- [[K-205]] GESCHLOSSEN durch D-205 (P1, 07.12.2026): IPCC AR6 GWP100 für eigene Umrechnungen (Kältemittel, E
- [[K-206]] Flug mit oder ohne RF bzw. EWF
- [[K-207]] EXIOBASE-Faktoren extrahieren (Download, pymrio) oder Alternative USEEIO
- [[K-208]] ecoinvent-Lizenz
- [[K-209]] Vergleich DESNZ 2025 für Sensitivität noch nicht erfasst
- [[K-210]] Entscheidung als D-ID: Kapitalgüter und IT spend-based mit EPA v1.3 (Käuferpreis mit Margen), da Bel
- [[K-211]] Entscheidung als D-ID: Kapitalgüter voll im Anschaffungsjahr in 3.2, keine Abschreibung (Scope 3 Sta
- [[K-212]] Annahme AN-ID: Notebook-PCF als Sensitivität; FRED-CSV H-005/H-006 in 03_Modell ablegen

## Alle

| ID | Punkt | Rolle | Status |
|---|---|---|---|
| [[K-01]] | Bilanzjahr 2024 oder 2025 | R1 P1 | geschlossen ([[D-201]]) |
| [[K-02]] | Sechs oder vier Standorte | R2 P1 | geschlossen (Boundary v2) |
| [[K-03]] | Innovation Transfer GmbH (15 %) | R2 P1 | geschlossen (Boundary v2) |
| [[K-04]] | Vermietete Fläche Innovationshaus | R2 P1 | geschlossen (Boundary v2) |
| [[K-05]] | Leasingobjekt Hafenstraße 21 | R2 P1 | geschlossen (Boundary v2) |
| [[K-06]] | Abgabetermin | R1 P1 | offen; bis Klärung [[AN-201]] |
| [[K-07]] | GWP-Set | R4 P2 | geschlossen ([[D-205]]) |
| [[K-08]] | Innovationshaus: Nutzung der übrigen Exklusivflächen (2.240 m² minus 620 m² = 1.620 m²) und Art der Wärmeerzeugung nicht belegt | R3 | Ersatzannahme [[AN-217]] (Projektsteuerung, [[D-203]]): Gemeinschaftswärme Scope 2, Sensitivität Scope 1; Register führt [[K-121]] |
| [[K-09]] | [[W-18]]: Rechnungssteller ist das HWG-Facility-Management (interne Verrechnung). Detailwerte 46.339,29 kWh Strom und 59.785,71 kWh Wärme entsprechen 48.000 bzw. 62.000 kWh abzüglich eines Flächenanteils von 620/2.240 am Gemeinschaftsverbrauch. Die Aufteilung ist nicht additiv konsistent | R3 | gelöst in Register v2 ([[AN-109]]): Der Mietflächenwert 48.000 bzw. 62.000 kWh enthält den Gemeinschaftsanteil 620/2.240; direkter Mieterverbrauch 46.339,29 kWh Strom und 59.785,71 kWh Wärme. Die Werte sind damit konsistent |
| [[K-10]] | [[W-01]] und [[W-09]]: Scope-Abdeckung und Methodik der Emissionsstatements nicht ausgewiesen | R3, R4 | Ersatzannahme [[AN-218]]: [[W-01]] und [[W-09]] gelten als Scope 1 und 2 des Beteiligungsunternehmens, anteilig nach Quote |
| [[K-11]] | [[E-01]]: Lease-Typ (Finance oder Operating) nicht ausgewiesen | R2 | Ersatzannahme [[AN-211]]: Operating Lease; unter OC ohne Ergebniswirkung, nur für Sensitivität relevant |
| [[K-12]] | Turmstraße 8 und Hafenstraße 21: Wärme aus Vermieteranlage; Turmstraße 8 ohne eigenen Wärmemengenzähler | R3 | Ersatzannahme [[AN-212]]: Wärme Turmstraße 8 über Flächenkennwert, Energieträger Erdgas; Register führt [[K-108]] |
| [[K-101]] | Strom Service GmbH 246.000 kWh gegen Vorjahr 24.900 kWh (Faktor 9,9) ohne Erklärung. Stellen- oder Erfassungsfehler wahrscheinlich. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-102]] | Strom JV 450,0 MWh gegen Vorjahr 44.700 kWh (Faktor 10). Komma- oder Einheitenfehler wahrscheinlich (45,0 MWh). | R3 | entfällt für Inventar ([[D-005]], JV außerhalb) |
| [[K-103]] | Positionen (Hardware 115.000, SaaS/Support 306.000 EUR) widersprechen Abrechnungsdetails (248.000 / 126.000 / 47.000 EUR). Summe identisch 421.000 EUR. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-104]] | Aktivierungsgrenze der HWG nicht im Datenraum. Vorläufig 800 EUR netto (GWG-Grenze § 6 Abs. 2 EStG) angenommen: Tische und Notebooks 3.2, Stühle und Monitore 3.1. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-105]] | Gleiche Reisekostenstelle HWG. Unklar, ob Pkw- und Bahn-km der Hafenstraße 21 bereits in [[G-22]] und [[W-03]] enthalten sind. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-106]] | Wärme A+B 25.11.2023 bis 25.11.2024. Dezember 2023 enthalten, Dezember 2024 fehlt. Lineare Abgrenzung unzulässig. | R3/R4 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-107]] | Strom Rheinpromenade 21.12.2023 bis 20.12.2024 mit elektrischer Wärme ([[H-15]]). Versatz 11 Tage, Wirkung gering. | R3 | geschlossen durch Ersatzannahme ([[D-203]]) |
| [[K-108]] | Wärme Turmstraße 8: zentrale Vermieterheizung ohne HWG-Zähler; kein Beleg. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-109]] | Wasser und Abwasser Rheinpromenade 12 und Maxstraße 29 sowie Wasser der Tochtergesellschaften ohne Beleg. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-110]] | Labor- und Sonderabfälle der Forschungs-GmbH laut [[C-02]] separat dokumentiert, Beleg fehlt. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-111]] | Abfall-E-Mails vom 15.10.2024 melden Jahresmengen bis 31.12.2024. Vollständigkeit Q4 nicht belegt. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-112]] | Einzelbelege decken nur 58 bis 91 % der Kontosummen ab (Blatt Abgleich [[W-20]]); Netto/Brutto nicht angegeben. | R3/R5 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-113]] | Erdgas in kWh ohne Angabe Hs oder Hi. Deutsche Gasrechnungen meist Brennwert (Hs). | R4 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-114]] | Hafenstraße 21: Stromprodukt nicht ausgewiesen; Energieträger der Vermieterheizung unbekannt. | R4 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-115]] | Erweiterungsfläche Labor West seit 01.07.2024 über Anschluss der Forschungs-GmbH versorgt; Nutzer nicht genannt. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-116]] | Zentrale Campusstromabrechnung EBS 4; Service GmbH und Forschungs-GmbH sitzen ebenfalls in 67059 mit eigenen Strombelegen. | R3 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-117]] | Hinweis in [[W-04]] unvollständig. Transport [[W-21]] nur separat, wenn der Produktfaktor für Server den Transport nicht enthält. | R4 | geschlossen durch Ersatzannahme ([[D-203]]) |
| [[K-118]] | Mietwagen Elektro 2.000 km in Positionen, nicht in Abrechnungsdetails. Taxi-km hochgerechnet. | R3 | geschlossen durch Ersatzannahme ([[D-203]]) |
| [[K-119]] | Interne Jahreshochrechnungen rechnen mit 365 Tagen; 2024 ist Schaltjahr. Eigene Normierung mit 366 Tagen. | R3 | geschlossen durch [[AN-101]] |
| [[K-120]] | Notstromaggregat: Eigentum Vermieter, Betrieb (Start/Stop) durch HWG. Scope 1 oder 3.8 hängt an AP 1. | R2 | erledigt ([[D-007]]) |
| [[K-121]] | Wärmeerzeugung Innovationshaus unbekannt; Gemeinschaftswärme Scope 1 (eigene Heizung HWG) oder Scope 2 (bezogene Wärme). | R2/R4 | geschlossen durch Ersatzannahme ([[D-203]], keine Anfragen an Dritte) |
| [[K-201]] | Lieferantenfaktoren Strom (Stromkennzeichnung 2024) fehlen; Lieferanten fiktiv | R4 | offen |
| [[K-202]] | Fernwärmefaktor ThermoRhein (AGFW FW 309-6) fehlt | R4 | offen |
| [[K-203]] | HKN-Nachweis für Ökostrom [[B-01]], [[G-10]] nur als Lieferantenaussage; Zulässigkeit nach Scope 2 Quality Criteria | R4 | offen |
| [[K-204]] | Erdgasrechnungen ohne Angabe Hs oder Hi; Annahme Brennwertbasis (entspricht [[K-113]] im Register) | R4 | offen |
| [[K-205]] | GESCHLOSSEN durch [[D-205]] (P1, 07.12.2026): IPCC AR6 GWP100 für eigene Umrechnungen (Kältemittel, Einzelgase); CO2e-Faktoren von UBA, TREMOD, DESNZ und EPA bleiben AR5 und werden als Limitation ausgewiesen. Ursprünglich: GWP-Mischung: UBA, TREMOD und DESNZ verwenden AR5; Projekt empfiehlt AR6. Entscheiden: AR6 nur wo Gase einzeln vorliegen (Kältemittel, Brennstoffe), sonst AR5 als Limitation | R4 | offen |
| [[K-206]] | Flug mit oder ohne RF bzw. EWF | R4 | offen |
| [[K-207]] | EXIOBASE-Faktoren extrahieren (Download, pymrio) oder Alternative USEEIO | R4 | offen |
| [[K-208]] | ecoinvent-Lizenz | R4 | offen |
| [[K-209]] | Vergleich DESNZ 2025 für Sensitivität noch nicht erfasst | R4 | offen |
| [[K-210]] | Entscheidung als D-ID: Kapitalgüter und IT spend-based mit EPA v1.3 (Käuferpreis mit Margen), da Belege keine Modelle nennen; von P1 am 07.12.2026 bestätigt | R4 | offen |
| [[K-211]] | Entscheidung als D-ID: Kapitalgüter voll im Anschaffungsjahr in 3.2, keine Abschreibung (Scope 3 Standard) | R4 | offen |
| [[K-212]] | Annahme AN-ID: Notebook-PCF als Sensitivität; FRED-CSV H-005/H-006 in 03_Modell ablegen | R4 | offen |

<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->

## Eigene Notizen

