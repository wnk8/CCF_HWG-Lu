---
typ: "index"
tags:
  - "typ/index"
  - "typ/pruefbefund"
---
# Index Prüfbefunde Rechenmodell

> [!note] Abbild von [[Arbeit/03_Modell/03_Pruefprotokoll_Rechenmodell_v1_2026-12-07.docx]], erzeugt am 07.12.2026.
> Maßgeblich ist das Quelldokument (G5). Änderungen dort vornehmen und den Vault neu erzeugen.

Rechenmodell: [[Arbeit/03_Modell/03_CCF_Rechenmodell_v3_2026-12-07.xlsx]]

Befunde: 10 niedrig, 5 mittel, 3 hoch

| Nr. | Schwere | Bereich | Befund | Bezug | Status |
|---|---|---|---|---|---|
| [[P-01]] | hoch | Aktivitätsdaten | [[B-01]] Strom Service GmbH geht im Basisfall mit 246.000 kWh ein (Schalter B01_KORR = 0). Vorjahr 24.900 kWh, Faktor 9,9 oh | A-2-009, A-2-009-V, [[AN-208]], [[K-101]] | geschlossen ([[D-212]]), Sensitivität AP 8 |
| [[P-02]] | hoch | Boundary, 3.15 | 3.15 übernimmt 30 % von 410 t ([[W-01]]) und 15 % von 120 t ([[W-09]]) ohne Scope-Abgrenzung. Mindestumfang nach Scope 3 Standar | A-3-087, A-3-088, [[AN-218]], [[D-117]], [[K-10]] | AP 8 Sensitivität |
| [[P-03]] | hoch | Vollständigkeit | Zwei bekannte Lücken fehlen im Modell. (a) Wärme Turmstraße 8: Ersatzannahme [[AN-212]] (Flächenkennwert, Erdgas, [[F-119]]) ist | Lücken Nr. 1; [[K-08]], [[K-12]], [[K-108]], [[AN-212]] | a) M-2-001 umgesetzt; b) geschlossen ([[D-215]]) |
| [[P-04]] | mittel | 3.7 Pendeln | (a) Mittlere einfache Distanz 17,6 km wird allen Verkehrsmitteln zugewiesen, auch Fuß und Rad (21 % der Pkm mit 0 g). Is | A-3-083-1 bis -4, [[AN-105]], [[AN-222]], [[AN-224]] | Schalter PEND_BESETZ; AP 8 |
| [[P-05]] | mittel | Scope 2 MB | Residualmix [[F-005]] auf alle Bezüge ohne HKN. Nach Scope 2 Guidance hat ein lieferantenspezifischer Faktor (Stromkennzeich | A-2-001, A-2-002, A-2-010; [[F-005]], [[F-007]]; [[K-116]] | geschlossen ([[D-214]]) |
| [[P-06]] | mittel | Scope 2 MB | HKN-Behandlung widersprüchlich: [[G-10]] "HKN entwertet laut Jahresabrechnung", Parameter HKN "Entwertungsnachweis liegt nic | A-2-004, A-2-009; [[AN-203]], [[K-203]] | geschlossen ([[D-216]]) |
| [[P-07]] | mittel | Doppelzählung | [[G-12]] ist eine zentrale Campusabrechnung. Ob Flächen der Service GmbH ([[B-01]]) oder Forschungs-GmbH ([[C-05]]) mitversorgt werd | A-2-001, A-2-009, A-2-010; [[K-116]], [[AN-216]] | geschlossen ([[D-213]]) |
| [[P-08]] | mittel | Qualitätssicherung | Stichprobe enthält statische Kontrollwerte aus demselben KI-Lauf wie das Modell; Spalte Prüfer R6 leer. Alle 139 Zeilen | Blatt Stichprobe; G4, G9 | offen |
| [[P-09]] | niedrig | 3.1 Güter | [[G-02]]: Belegregister nennt 22.800 EUR netto mit enthaltener Gutschrift (16.200 + 6.600). Modell kürzt Toner 16.200 EUR zu | A-3-001; [[D-114]]; Parameter TONER_EUR | behoben ([[D-211]]) |
| [[P-10]] | niedrig | 3.5 Abfall | [[F-041]] (6,41 kg/t) bildet nur den Transport ab (Cut-off). Auch Sonderabfälle [[H-16]] laufen mit Restmüllfaktor. | A-3-041 ff., A-3-044 bis -046; [[F-041]] | AP 8, Limitation |
| [[P-11]] | niedrig | 3.6 Systemgrenzen | Uneinheitlich: TREMOD (Bahn, Inlandsflug) inkl. Vorkette; DESNZ-Straßenfaktoren (Privat-Pkw, Mietwagen, Taxi) nur Tank-t | A-3-066, A-3-070 ff.; [[F-031]], [[F-035]], [[F-036]] | Limitation (Lücken Nr. 9) |
| [[P-12]] | niedrig | 3.6 Einheit | Taxi: 3.100 km aus Fahrtenlisten (Fahrzeug-km) werden als Pkm mit [[F-036]] bewertet. | A-3-072; [[AN-107]] | [[AN-225]] |
| [[P-13]] | niedrig | Faktorkonsistenz | [[F-039]] im Modell "Fahrrad und Fußweg, 0 g"; im Faktorregister v7 ist [[F-039]] "Pedelec, 3 g/Pkm". Eine F-ID, zwei Inhalte (G | A-3-083-3, -4 | behoben (F-121) |
| [[P-14]] | niedrig | Formeln | [[F-119]] und [[F-120]] enthalten 0,1829 und 0,03021 als Konstanten statt Verweis auf [[F-014]] und [[F-020]] (G5). | Faktoren F60, F61 | behoben (Zellverweis) |
| [[P-15]] | niedrig | Dokumentation | Hinweise nennen Faktorregister v6 (gültig v7); Parameter GWP_AR6 verweist auf "[[D-205]] (Entwurf)"; Lücken Nr. 7 offen, obw | Hinweise, Parameter C2, Lücken | behoben |
| [[P-16]] | niedrig | Zeitliche Abgrenzung | [[G-06]] (21.12.2023 bis 20.12.2024, elektrische Wärme) ist nicht abgegrenzt, obwohl [[K-107]] dies vorsieht. | A-2-002; [[AN-111]], [[K-107]] | [[AN-111]] (unwesentlich) |
| [[P-17]] | niedrig | Intensitäten | Zähler enthält Töchter und 3.15, Nenner 320 Beschäftigte nur Kernhochschule ([[H-12]]). Pendeln der Töchter fehlt (Lücke 5). | Summen C33, C34 | Beschriftung ergänzt |
| [[P-18]] | niedrig | Faktorqualität | Residualmix nur CO2, LB in CO2e (Gase uneinheitlich); UBA-LB enthält Netzverluste, die nach GHG Protocol in 3.3 gehören; | [[F-001]], [[F-005]], [[F-009]]; A-2-015, A-3-086 | Limitation Bericht |

Der Erledigungsstand wird unter der Zeile AUTO ENDE der jeweiligen Notiz festgehalten.

<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->

## Eigene Notizen

