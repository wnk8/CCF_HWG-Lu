---
typ: "arbeitspaket"
ap: "6"
titel: "Rechenmodell"
status: "Entwurf v3, Modellbefunde eingearbeitet"
rolle: "[[R5 Modell]]"
phase: "4"
kritischer_pfad: true
tags:
  - "typ/arbeitspaket"
  - "status/entwurf-v3"
  - "phase/4"
---
# AP 6: Rechenmodell

| Feld | Inhalt |
|---|---|
| Status | Entwurf v3, Modellbefunde eingearbeitet |
| Rolle | [[R5 Modell]] |
| Phase | 4 |
| Artefakt | A4 |
| Kritischer Pfad | ja |
| Ziel | Nachvollziehbare Berechnung von der Einzelzeile bis zur Scope-Summe |
| Input | Aktivitätsregister, Faktorregister, Boundary-Tabelle |
| Output | Rechenmodell (Excel) |
| Abnahme | Stichprobe von mindestens 20 % der Zeilen von Hand nachgerechnet; alle Summen über Formeln |

## Schritte

1. Je A-ID: Aktivität, F-ID, Formel, Ergebnis in kg und t CO₂e, Einbeziehungsquote, Scope, Kategorie
2. Summen je Einheit, Scope, Kategorie
3. Scope 2 LB und MB in getrennten Spalten
4. Keine fest eingetippten Ergebniswerte

## Formel

$$E_i = A_i \cdot EF_i \cdot w_{\text{Einheit}(i)}$$

$$E_{\text{gesamt, LB}} = E_{S1} + E_{S2,\text{LB}} + E_{S3}, \qquad E_{\text{gesamt, MB}} = E_{S1} + E_{S2,\text{MB}} + E_{S3}$$

## Verknüpfte Notizen

[[Index Faktoren]] · [[Index Einheiten]] · [[Index Prüfbefunde]]

## Dokumente

- [[Arbeit/03_Modell/03_CCF_Rechenmodell_v3_2026-12-07.xlsx]]
- [[Arbeit/03_Modell/03_Pruefprotokoll_Rechenmodell_v1_2026-12-07.docx]]
- [[Datenerfassung CCF1.xlsx]]

← [[AP 05 Emissionsfaktorregister]] · [[00_Start|Start]] · [[AP 07 Vier-Augen-Prüfung und Audit Trail]] →

<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->

## Eigene Notizen

