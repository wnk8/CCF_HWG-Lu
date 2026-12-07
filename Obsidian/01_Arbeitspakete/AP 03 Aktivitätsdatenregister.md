---
typ: "arbeitspaket"
ap: "3"
titel: "Aktivitätsdatenregister"
status: "KI-Entwurf, Vier-Augen-Prüfung offen"
rolle: "[[R3 Datenerhebung]]"
phase: "2"
kritischer_pfad: true
tags:
  - "typ/arbeitspaket"
  - "status/ki-entwurf"
  - "phase/2"
---
# AP 3: Aktivitätsdatenregister

| Feld | Inhalt |
|---|---|
| Status | KI-Entwurf, Vier-Augen-Prüfung offen |
| Rolle | [[R3 Datenerhebung]] |
| Phase | 2 |
| Artefakt | A2 |
| Kritischer Pfad | ja |
| Ziel | Alle einbezogenen Aktivitätsdaten mit Einheit, Zeitraum und Belegbezug |
| Input | Belegregister, Excel-Vorlage als Kopie |
| Output | Befülltes Dateneingabesheet, Aktivitätsregister |
| Abnahme | Jede Zeile hat A-ID, Beleg-ID, Einheit, Status mindestens erfasst |

## Schritte

1. Werte aus Belegen extrahieren
2. Plausibilisieren (Einheit, Dezimalstellen, Zählerstand, Vorjahr, Gutschrift, Storno, Korrektur)
3. Fremdanteile abziehen
4. Zeiträume auf 2024 abgrenzen
5. In die Vorlagenkopie übertragen
6. Blätter ohne Eingabestruktur (3.8, 3.10, 3.14) ergänzen oder Nichtanwendbarkeit begründen

## Formel

$$A_{2024} = A_{\text{Beleg}} \cdot \frac{t_{\text{Überlappung mit 2024}}}{t_{\text{Leistungszeitraum}}}$$

## Verknüpfte Notizen

[[K-101]] · [[K-102]] · [[K-103]] · [[K-104]] · [[K-105]] · [[K-106]] · [[K-107]] · [[K-108]] · [[K-109]] · [[K-110]] · [[K-111]] · [[K-112]] · [[K-113]] · [[K-114]] · [[K-115]] · [[K-116]] · [[K-117]] · [[K-118]] · [[K-119]] · [[K-120]] · [[K-121]]

## Dokumente

- [[Arbeit/02_Register/02_Beleg_Aktivitaetsregister_v4_2026-12-07.xlsx]]
- [[Datenerfassung CCF1.xlsx]]

← [[AP 02 Belegscreening]] · [[00_Start|Start]] · [[AP 04 Lücken, Hochrechnungen und Proxys]] →

<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->

## Eigene Notizen

