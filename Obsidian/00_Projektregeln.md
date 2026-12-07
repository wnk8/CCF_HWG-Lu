---
typ: "regeln"
tags:
  - "typ/regeln"
---
# Projektregeln

## Arbeitsprinzipien

| Nr. | Prinzip | Konsequenz |
|---|---|---|
| G1 | Boundary vor Rechnung | Kein Wert wird berechnet, bevor AP 1 freigegeben ist |
| G2 | Jeder Wert hat eine Beleg-ID | Ohne Beleg nur als dokumentierte Annahme mit AN-ID |
| G3 | Ordner ist kein Nachweis | Zugehörigkeit nur über Rechnungsempfänger, Vertrag, Leistungszeitraum |
| G4 | Vier-Augen-Prinzip | Jeder übertragene Wert wird von einer zweiten Person gegen das PDF geprüft |
| G5 | Ein Wert, eine Stelle | Werte nur im Aktivitätsregister; Modell, Bericht und Vault verweisen darauf |
| G6 | Einheiten explizit | Jede Zahl trägt eine Einheit; Umrechnungen als Formel im Modell |
| G7 | Keine Scheingenauigkeit | Rechnen mit voller Genauigkeit, berichten gerundet |
| G8 | Brutto bleibt Brutto | Keine Verrechnung von Kompensation, Zertifikaten, vermiedenen Emissionen |
| G9 | KI prüfen und dokumentieren | Jede relevante KI-Nutzung im Decision Log; jede KI-Zahl verifiziert |
| G10 | Originale unverändert | Arbeit nur in Kopien; Studentenpaket und Vorlage bleiben unberührt |

## ID-Systematik

| Objekt | Format | Beispiel |
|---|---|---|
| Beleg | vorgegeben | G-12 |
| Aktivitätszeile | A-&lt;Scope>-&lt;lfd. Nr.> | A-2-004 |
| Emissionsfaktor | F-&lt;lfd. Nr.> | F-017 |
| Entscheidung | D-&lt;lfd. Nr.> | D-003 |
| Annahme oder Proxy | AN-&lt;lfd. Nr.> | AN-008 |
| Offener Punkt | K-&lt;lfd. Nr.> | K-01 |

## ID-Bereiche

| Bereich | Verwendung |
|---|---|
| D-001 ff. | Boundary, AP 1 |
| D-101 ff., AN-101 ff., K-101 ff. | Register, AP 2 und 3 |
| D-201 ff., AN-201 ff. | Projektsteuerung |
| K-01 bis K-07 | Projektsteuerung, AP 0 |
| K-08 bis K-12 | Boundary |
| K-201 ff. | Faktorregister, AP 5 |

## Prüfstatus

| Status | Bedeutung |
|---|---|
| offen | noch nicht bearbeitet |
| erfasst | Bearbeiter hat erfasst |
| geprüft | Zweitprüfer hat gegen Beleg bestätigt |
| Abweichung | Zweitprüfer hat Fehler gefunden |
| ausgeschlossen | bewusst nicht in der Bilanz, mit D-ID begründet |

## Dateikonvention

`<Nr>_<Inhalt>_v<Version>_<JJJJ-MM-TT>`, alte Versionen nach `Arbeit/99_Archiv`.

<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->

## Eigene Notizen

