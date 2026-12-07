---
typ: "moc"
tags:
  - "typ/moc"
---
# CCF HWG Ludwigshafen 2024

Modul BNM572, Teilmodul CCF, WiSe 2026/27. Bilanzjahr 2024 ([[D-201]]), Operational Control ([[D-001]]).

Stand des Vaults: 07.12.2026. Quellen: [[Arbeit/02_Register/02_Beleg_Aktivitaetsregister_v4_2026-12-07.xlsx|Register]], [[Arbeit/01_Boundary/01_Boundary_v2_2026-12-07.docx|Boundary]], [[Arbeit/03_Modell/Quellen/03_Faktorregister_v7_2026-12-07.xlsx|Faktorregister]].

## Navigation

| Bereich | Einstieg |
|---|---|
| Regeln | [[00_Projektregeln]] · [[00_Abgabecheckliste]] |
| Arbeitspakete | [[AP 00 Start und Klärung\|AP 0]] · [[AP 01 Organisationsgrenze\|AP 1]] · [[AP 02 Belegscreening\|AP 2]] · [[AP 03 Aktivitätsdatenregister\|AP 3]] · [[AP 04 Lücken, Hochrechnungen und Proxys\|AP 4]] · [[AP 05 Emissionsfaktorregister\|AP 5]] · [[AP 06 Rechenmodell\|AP 6]] · [[AP 07 Vier-Augen-Prüfung und Audit Trail\|AP 7]] · [[AP 08 Datenqualität und Unsicherheit\|AP 8]] · [[AP 09 Auswertung, Hotspots und Maßnahmen\|AP 9]] · [[AP 10 Projektbericht\|AP 10]] · [[AP 11 Präsentation\|AP 11]] |
| Organisationsgrenze | [[Index Einheiten]] |
| Belege | [[Belegindex]] · [[Belege.base]] |
| Entscheidungen | [[Index Entscheidungen]] (35) |
| Annahmen | [[Index Annahmen]] (31) |
| Klärungspunkte | [[Index Klärungspunkte]] (45, davon offen 18) |
| Faktoren | [[Index Faktoren]] (81) · [[Faktorquellen]] |
| Rollen | [[Index Rollen]] · [[Vier-Augen-Matrix]] |
| Modell und Prüfung | [[Arbeit/03_Modell/03_CCF_Rechenmodell_v2_2026-12-07.xlsx\|Rechenmodell]] · [[Index Prüfbefunde]] (18) |
| Dokumente | [[Arbeitsdokumente]] |
| Abfragen | [[Belege.base]] · [[Register.base]] |

## Arbeitspakete

| AP | Rolle | Phase | Status | Kritischer Pfad |
|---|---|---|---|---|
| [[AP 00 Start und Klärung]] | [[R1 Projektleitung]] | 1 | abgeschlossen |  |
| [[AP 01 Organisationsgrenze]] | [[R2 Boundary]] | 1 | freigegeben | ja |
| [[AP 02 Belegscreening]] | [[R3 Datenerhebung]] | 2 | KI-Entwurf, Vier-Augen-Prüfung offen | ja |
| [[AP 03 Aktivitätsdatenregister]] | [[R3 Datenerhebung]] | 2 | KI-Entwurf, Vier-Augen-Prüfung offen | ja |
| [[AP 04 Lücken, Hochrechnungen und Proxys]] | [[R3 Datenerhebung]] | 3 | in Arbeit |  |
| [[AP 05 Emissionsfaktorregister]] | [[R4 Faktoren]] | 3 | Entwurf, GWP-Set festgelegt (D-205), Prüfung R6 offen |  |
| [[AP 06 Rechenmodell]] | [[R5 Modell]] | 4 | Entwurf, Prüfbefunde offen | ja |
| [[AP 07 Vier-Augen-Prüfung und Audit Trail]] | [[R6 Qualitätssicherung]] | 4 | Modellprüfung v1 erfolgt, Belegprüfung offen | ja |
| [[AP 08 Datenqualität und Unsicherheit]] | [[R6 Qualitätssicherung]] | 5 | offen |  |
| [[AP 09 Auswertung, Hotspots und Maßnahmen]] | [[R7 Bericht und Präsentation]] | 5 | offen |  |
| [[AP 10 Projektbericht]] | [[R7 Bericht und Präsentation]] | 6 | offen |  |
| [[AP 11 Präsentation]] | [[R7 Bericht und Präsentation]] | 6 | offen |  |

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Belege | 96 |
| Aktivitätszeilen | 110 |
| Aktivitätszeilen Scope 1 | 7 |
| Aktivitätszeilen Scope 2 | 15 |
| Aktivitätszeilen Scope 3 | 88 |
| Aktivitätszeilen Status offen | 102 |
| Aktivitätszeilen Status ausgeschlossen | 8 |

## Offene Klärungspunkte (18)

- [[K-06]] Abgabetermin
- [[K-08]] Innovationshaus: Nutzung der übrigen Exklusivflächen (2.240 m² minus 620 m² = 1.620 m²) und Art der Wärmeerzeu
- [[K-10]] W-01 und W-09: Scope-Abdeckung und Methodik der Emissionsstatements nicht ausgewiesen
- [[K-11]] E-01: Lease-Typ (Finance oder Operating) nicht ausgewiesen
- [[K-12]] Turmstraße 8 und Hafenstraße 21: Wärme aus Vermieteranlage; Turmstraße 8 ohne eigenen Wärmemengenzähler
- [[K-120]] Notstromaggregat: Eigentum Vermieter, Betrieb (Start/Stop) durch HWG. Scope 1 oder 3.8 hängt an AP 1.
- [[K-201]] Lieferantenfaktoren Strom (Stromkennzeichnung 2024) fehlen; Lieferanten fiktiv
- [[K-202]] Fernwärmefaktor ThermoRhein (AGFW FW 309-6) fehlt
- [[K-203]] HKN-Nachweis für Ökostrom B-01, G-10 nur als Lieferantenaussage; Zulässigkeit nach Scope 2 Quality Criteria
- [[K-204]] Erdgasrechnungen ohne Angabe Hs oder Hi; Annahme Brennwertbasis (entspricht K-113 im Register)
- [[K-205]] GESCHLOSSEN durch D-205 (P1, 07.12.2026): IPCC AR6 GWP100 für eigene Umrechnungen (Kältemittel, Einzelgase)
- [[K-206]] Flug mit oder ohne RF bzw. EWF
- [[K-207]] EXIOBASE-Faktoren extrahieren (Download, pymrio) oder Alternative USEEIO
- [[K-208]] ecoinvent-Lizenz
- [[K-209]] Vergleich DESNZ 2025 für Sensitivität noch nicht erfasst
- [[K-210]] Entscheidung als D-ID: Kapitalgüter und IT spend-based mit EPA v1.3 (Käuferpreis mit Margen), da Belege keine 
- [[K-211]] Entscheidung als D-ID: Kapitalgüter voll im Anschaffungsjahr in 3.2, keine Abschreibung (Scope 3 Standard)
- [[K-212]] Annahme AN-ID: Notebook-PCF als Sensitivität; FRED-CSV H-005/H-006 in 03_Modell ablegen

## Zeitplan relativ zum Abgabetag T

| Phase | Arbeitspakete | Zeitraum | Meilenstein |
|---|---|---|---|
| 1 | AP 0, AP 1 | T−21 bis T−19 | Boundary freigegeben |
| 2 | AP 2, AP 3 | T−19 bis T−13 | Belegregister vollständig, Aktivitätsregister erfasst |
| 3 | AP 4, AP 5 | T−15 bis T−11 | Lücken geschlossen, Faktoren freigegeben |
| 4 | AP 6, AP 7 | T−11 bis T−8 | Modell gerechnet, 100 % geprüft |
| 5 | AP 8, AP 9 | T−8 bis T−6 | Qualität, Hotspots, Maßnahmen |
| 6 | AP 10, AP 11 | T−6 bis T−1 | Bericht und Präsentation, Probelauf |

Abgabetermin offen ([[K-06]]), Arbeitsannahme [[AN-201]].

## Rechenkern

$$E_i = A_i \cdot EF_i \cdot w_{\text{Einheit}(i)}$$

$$E_{\text{gesamt, LB}} = E_{S1} + E_{S2,\text{LB}} + E_{S3}, \qquad E_{\text{gesamt, MB}} = E_{S1} + E_{S2,\text{MB}} + E_{S3}$$

<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->

## Eigene Notizen

