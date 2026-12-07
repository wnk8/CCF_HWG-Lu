#!/usr/bin/env python3
"""Obsidian-Vault für das CCF-Projekt HWG Ludwigshafen 2024 erzeugen.

Der Projektordner ist der Vault. Alle erzeugten Notizen liegen in ``Obsidian/``.
Quellen (maßgeblich, Regel G5): jeweils neueste Version außerhalb von 99_Archiv
  Arbeit/**/02_Beleg_Aktivitaetsregister_v*.xlsx
  Arbeit/**/03_Faktorregister_v*.xlsx
  Arbeit/**/01_Boundary_v*.docx
  Arbeit/**/00_Rollen_offene_Punkte_v*.docx
  Arbeit/**/00_Anfragen_Dritte_v*.docx
  Studentenpaket/**/<Beleg-ID>_*.pdf

Aufruf:   python3 Obsidian/_build/vault_build.py [Projektordner]
Benötigt: openpyxl, python-docx  (pip install openpyxl python-docx)

Erneuter Aufruf überschreibt nur den automatisch erzeugten Teil einer Notiz.
Text unterhalb der Markierungszeile AUTO_END bleibt erhalten. Bestehende Dateien
außerhalb von ``Obsidian/`` und vorhandene ``.obsidian``-Einstellungen werden
nicht verändert. Zahlenwerte aus Aktivitäts- und Faktorregister werden bewusst
nicht übernommen (G5: ein Wert, eine Stelle).
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import docx
import openpyxl

# --------------------------------------------------------------------------- #
# Pfade und Konstanten
# --------------------------------------------------------------------------- #
ROOT = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
VAULT_DIR = "Obsidian"
VAULT = ROOT / VAULT_DIR
ARBEIT = ROOT / "Arbeit"
PAKET = ROOT / "Studentenpaket"
TODAY = dt.date.today().strftime("%d.%m.%Y")

AUTO_END = "<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->"
DEFAULT_USER = "\n\n## Eigene Notizen\n\n"

# Projektstand der Arbeitspakete. Bei Fortschritt hier anpassen und Skript neu ausführen.
AP_STATUS = {
    0: "abgeschlossen",
    1: "freigegeben",
    2: "KI-Entwurf, Vier-Augen-Prüfung offen",
    3: "KI-Entwurf, Vier-Augen-Prüfung offen",
    4: "in Arbeit",
    5: "Entwurf, GWP-Set festgelegt (D-205), Prüfung R6 offen",
    6: "Entwurf v3, Modellbefunde eingearbeitet",
    7: "Modellbefunde eingearbeitet, Personenprüfung offen",
    8: "offen",
    9: "offen",
    10: "offen",
    11: "offen",
}

# Belegpräfix -> (Einheit-Notiz, Datengruppe)
PREFIX = {
    "B": ("Einheit Service GmbH", "D1"),
    "C": ("Einheit Forschungs-GmbH", "D1"),
    "D": ("Einheit Campus Joint Venture", "D1"),
    "E": ("Einheit Hafenstraße 21", "D1"),
    "G": ("Einheit Kernhochschule", "D2"),
    "H": ("Einheit Kernhochschule", "D3"),
    "W": ("Einheit Kernhochschule", "D3"),
}
EINHEIT_NOTES = [  # Reihenfolge wie Boundary-Tabelle
    "Einheit Kernhochschule",
    "Einheit Service GmbH",
    "Einheit Forschungs-GmbH",
    "Einheit Campus Joint Venture",
    "Einheit Innovation Transfer GmbH",
    "Einheit Hafenstraße 21",
    "Einheit Innovationshaus Mietfläche",
]
PERSONEN = {"P1": "P1", "P2": "P2", "P3": "P3"}

ID_RE = re.compile(
    r"(?<![\w/\[|.-])(P-\d{2}|AN-\d{3}|D-\d{3}|K-\d{2,3}|F-\d{3}|Q-\d{2}|[BCDEGHW]-\d{2})(?!\d)(?!-\d)"
)
KNOWN: set[str] = set()  # Notiznamen, auf die verlinkt werden darf


# --------------------------------------------------------------------------- #
# Hilfsfunktionen
# --------------------------------------------------------------------------- #
def fmt(v) -> str:
    if v is None:
        return ""
    if isinstance(v, (dt.datetime, dt.date)):
        return v.strftime("%d.%m.%Y")
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def slug(s: str) -> str:
    s = s.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        s = s.replace(a, b)
    s = re.sub(r"[^a-z0-9/]+", "-", s).strip("-")
    return s or "leer"


def oneline(s: str, n: int = 110) -> str:
    return re.sub(r"\s+", " ", s or "").strip()[:n]


def rnr(rolle: str) -> str | None:
    m = re.match(r"(R\d)", rolle or "")
    return m.group(1) if m else None


def link(text: str) -> str:
    """IDs in Wikilinks umwandeln, sofern eine Notiz existiert."""
    if not text:
        return ""
    return ID_RE.sub(lambda m: f"[[{m.group(1)}]]" if m.group(1) in KNOWN else m.group(1), text)


def cell(text: str) -> str:
    """Text für Markdown-Tabellenzellen."""
    return link(fmt(text)).replace("|", "\\|").replace("\r", "").replace("\n", "<br>")


def table(header: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def flink(p: Path | None, alias: str | None = None, in_table: bool = False) -> str:
    if p is None:
        return "nicht vorhanden"
    sep = "\\|" if in_table else "|"
    return f"[[{rel(p)}{sep}{alias}]]" if alias else f"[[{rel(p)}]]"


def yaml(fm: dict) -> str:
    lines = ["---"]
    for k, v in fm.items():
        if v is None or v == "" or v == []:
            continue
        if isinstance(v, list):
            lines.append(f"{k}:")
            lines += [f"  - {json.dumps(str(x), ensure_ascii=False)}" for x in v]
        elif isinstance(v, bool):
            lines.append(f"{k}: {'true' if v else 'false'}")
        else:
            lines.append(f"{k}: {json.dumps(str(v), ensure_ascii=False)}")
    lines.append("---\n")
    return "\n".join(lines)


WRITTEN: list[Path] = []


def write_note(relpath: str, fm: dict, body: str, user_default: str = DEFAULT_USER) -> None:
    p = VAULT / relpath
    p.parent.mkdir(parents=True, exist_ok=True)
    keep = user_default
    if p.exists():
        old = p.read_text(encoding="utf-8")
        i = old.find(AUTO_END)
        if i >= 0:
            keep = old[i + len(AUTO_END):]
    p.write_text(yaml(fm) + body.rstrip() + "\n\n" + AUTO_END + keep, encoding="utf-8")
    WRITTEN.append(p)


def write_raw(relpath: str, content: str, overwrite: bool = True) -> None:
    p = VAULT / relpath
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists() and not overwrite:
        return
    p.write_text(content, encoding="utf-8")
    WRITTEN.append(p)


def stand_hinweis(quelle: Path | None) -> str:
    q = flink(quelle) if quelle else "Quelldokument"
    return (f"> [!note] Abbild von {q}, erzeugt am {TODAY}.\n"
            "> Maßgeblich ist das Quelldokument (G5). Änderungen dort vornehmen und den Vault neu erzeugen.\n")


def status_klasse(s: str) -> str:
    t = (s or "").lower()
    if t.startswith(("geschlossen", "gelöst", "erledigt", "eingearbeitet", "behoben", "korrigiert", "umgesetzt")):
        return "geschlossen"
    if t.startswith("entfällt"):
        return "entfaellt"
    return "offen"


# --------------------------------------------------------------------------- #
# Quellen finden und lesen
# --------------------------------------------------------------------------- #
def latest(pattern: str) -> Path | None:
    cands = [p for p in ARBEIT.rglob(pattern) if "99_Archiv" not in p.parts and not p.name.startswith("~$")]
    if not cands:
        return None
    def ver(p: Path) -> int:
        m = re.search(r"_v(\d+)_", p.name)
        return int(m.group(1)) if m else 0
    return max(cands, key=lambda p: (ver(p), p.name))


def sheet_rows(wb, name: str, first_header: str) -> list[dict]:
    if name not in wb.sheetnames:
        return []
    rows = list(wb[name].iter_rows(values_only=True))
    for i, r in enumerate(rows):
        if r and fmt(r[0]) == first_header:
            hdr = [fmt(h) for h in r]
            out = []
            for rr in rows[i + 1:]:
                if not rr or not fmt(rr[0]):
                    continue
                out.append({hdr[j]: rr[j] for j in range(len(hdr)) if hdr[j]})
            return out
    return []


def docx_table(path: Path | None, first_header: str) -> list[dict]:
    if path is None:
        return []
    d = docx.Document(str(path))
    for t in d.tables:
        hdr = [c.text.strip() for c in t.rows[0].cells]
        if hdr and hdr[0] == first_header:
            return [{hdr[j]: r.cells[j].text.strip() for j in range(len(hdr))} for r in t.rows[1:]]
    return []


def docx_table_by_cols(path: Path | None, cols: list[str]) -> list[dict]:
    if path is None:
        return []
    d = docx.Document(str(path))
    for t in d.tables:
        hdr = [c.text.strip() for c in t.rows[0].cells]
        if hdr[: len(cols)] == cols:
            return [{hdr[j]: r.cells[j].text.strip() for j in range(len(hdr))} for r in t.rows[1:]]
    return []


# --------------------------------------------------------------------------- #
# Daten laden
# --------------------------------------------------------------------------- #
SRC = {
    "register": latest("02_Beleg_Aktivitaetsregister_v*.xlsx"),
    "faktoren": latest("03_Faktorregister_v*.xlsx"),
    "boundary": latest("01_Boundary_v*.docx"),
    "rollen": latest("00_Rollen_offene_Punkte_v*.docx"),
    "anfragen": latest("00_Anfragen_Dritte_v*.docx"),
    "plan": latest("00_Projektplan_v*.md"),
    "extern": latest("00_Externe_Daten_v*.docx"),
    "modell": latest("03_CCF_Rechenmodell_v*.xlsx"),
    "pruefung": latest("03_Pruefprotokoll_Rechenmodell_v*.docx"),
    "log": latest("00_Decision_Audit_Log_v*.xlsx"),
    "scope3": latest("00_Scope3_Relevanz_v*.docx"),
    "pruefhilfen": latest("00_Pruefhilfen_Schritt1_v*.docx"),
    "restarbeiten": latest("00_Restarbeiten_v15_v*.docx"),
}
for k in ("register", "boundary"):
    if SRC[k] is None:
        sys.exit(f"Quelle fehlt: {k}")

wb_reg = openpyxl.load_workbook(SRC["register"], data_only=True, read_only=True)
BELEGE = sheet_rows(wb_reg, "Belegregister", "Beleg-ID")
AKT = sheet_rows(wb_reg, "Aktivitätsregister", "A-ID")
KL = sheet_rows(wb_reg, "Klärungsliste", "K-ID")
DLOG = sheet_rows(wb_reg, "Decision Log", "ID")

wb_f = openpyxl.load_workbook(SRC["faktoren"], data_only=True, read_only=True) if SRC["faktoren"] else None
FAKT = sheet_rows(wb_f, "Faktorregister", "F-ID") if wb_f else []
QUELLEN = sheet_rows(wb_f, "Quellen", "Q-ID") if wb_f else []
F_OFFEN = sheet_rows(wb_f, "Offene Punkte", "ID") if wb_f else []
SOLL_IST = sheet_rows(wb_f, "Soll-Ist", "Nr.") if wb_f else []
HILFS = sheet_rows(wb_f, "Hilfsgrößen", "ID") if wb_f else []

B_EINH = docx_table(SRC["boundary"], "Nr.")  # Einheitenliste (erste Tabelle mit "Nr.")
B_EINH = [r for r in B_EINH if "Einheit" in r]
B_TAB = docx_table_by_cols(SRC["boundary"], ["Einheit", "Quote", "FC ja/nein + Beleg"])
B_K = docx_table_by_cols(SRC["boundary"], ["ID", "Punkt", "Status nach AP 1"])
B_D = docx_table_by_cols(SRC["boundary"], ["ID", "Typ", "Gegenstand", "Begründung"])
R_TEAM = docx_table(SRC["rollen"], "Kürzel")
R_ROLLEN = docx_table(SRC["rollen"], "Rolle")
R_MATRIX = docx_table(SRC["rollen"], "Gruppe")
R_K = docx_table_by_cols(SRC["rollen"], ["ID", "Punkt", "Bewertung"])
R_D = docx_table_by_cols(SRC["rollen"], ["ID", "Datum", "Typ"])
A_AN = docx_table(SRC["anfragen"], "AN-ID")
P_BEF = [r for r in docx_table_by_cols(SRC["pruefung"], ["Nr.", "Schwere", "Bereich", "Befund"])
         if re.fullmatch(r"P-\d{2}", r.get("Nr.", ""))]

PDFS: dict[str, Path] = {}
for p in PAKET.rglob("*.pdf"):
    m = re.match(r"([BCDEGHW]-\d{2})_", p.name)
    if m:
        PDFS[m.group(1)] = p
AUFGABE = next(iter(PAKET.glob("00_Aufgabenstellung*.pdf")), None)
KICKOFF = next(iter(ROOT.glob("Kick_off*.pdf")), None)
VORLAGE = ROOT / "Datenerfassung CCF1.xlsx"

# --------------------------------------------------------------------------- #
# Objekte zusammenführen
# --------------------------------------------------------------------------- #
# Entscheidungen
DEC: dict[str, dict] = {}
for r in B_D:
    DEC[r["ID"]] = dict(id=r["ID"], typ=r.get("Typ", ""), gegenstand=r.get("Gegenstand", ""),
                        begruendung=r.get("Begründung", ""), betroffen=r.get("Betroffene IDs", ""),
                        wirkung=r.get("Ergebniswirkung", ""), verantwortlich="P1 (R2)", pruefer="P3 (R6)",
                        status="freigegeben", ap=1, quelle=SRC["boundary"], datum="07.12.2026")
for r in R_D:
    DEC[r["ID"]] = dict(id=r["ID"], typ=r.get("Typ", ""), gegenstand=r.get("Gegenstand", ""),
                        begruendung=r.get("Begründung", ""), betroffen=r.get("Betroffene IDs", ""),
                        wirkung="", verantwortlich=r.get("Verantwortlich", ""), pruefer=r.get("Prüfer", ""),
                        status="festgelegt", ap=0, quelle=SRC["rollen"], datum=r.get("Datum", ""))
# Annahmen
ANN: dict[str, dict] = {}
for r in DLOG:
    i = fmt(r.get("ID"))
    obj = dict(id=i, typ=fmt(r.get("Typ")), gegenstand=fmt(r.get("Gegenstand")),
               begruendung=fmt(r.get("Begründung")), betroffen=fmt(r.get("betroffene IDs")),
               wirkung=fmt(r.get("Ergebniswirkung")), verantwortlich=fmt(r.get("Verantwortlich")),
               pruefer=fmt(r.get("Prüfer")), status=fmt(r.get("Status")), quelle=SRC["register"],
               datum=fmt(r.get("Datum")))
    if i.startswith("D-"):
        obj["ap"] = 2
        DEC[i] = obj
    elif i.startswith("AN-"):
        obj["ap"] = 4
        ANN[i] = obj
for r in A_AN:
    i = r["AN-ID"]
    base = ANN.get(i, {})
    ANN[i] = dict(id=i, typ="Ersatzannahme (Projektsteuerung)", gegenstand=r.get("Annahme", ""),
                  begruendung=base.get("begruendung", ""), betroffen=", ".join(
                      x for x in [r.get("Klärungspunkt", ""), base.get("betroffen", "")] if x),
                  wirkung=r.get("Wirkung", "") or base.get("wirkung", ""), verantwortlich="P1 (R1)",
                  pruefer=base.get("pruefer", ""), status=base.get("status", "") or "festgelegt (D-203)",
                  quelle=SRC["anfragen"], datum="07.12.2026", ap=4)
# Klärungspunkte
KP: dict[str, dict] = {}
for r in B_K:
    KP[r["ID"]] = dict(id=r["ID"], punkt=r.get("Punkt", ""), bewertung="", vorgehen="",
                       rolle=r.get("Rolle", ""), status=r.get("Status nach AP 1", ""), belege="",
                       ersatz="", quelle=SRC["boundary"], ap=1, stand_ap1="")
for r in R_K:
    prev = KP.get(r["ID"], {})
    KP[r["ID"]] = dict(id=r["ID"], punkt=r.get("Punkt", ""), bewertung=r.get("Bewertung", ""),
                       vorgehen=r.get("Vorgehen", ""), rolle=r.get("Rolle", ""), status=r.get("Status", ""),
                       belege="", ersatz="", quelle=SRC["rollen"], ap=0,
                       stand_ap1=prev.get("status", ""))
for r in KL:
    i = fmt(r.get("K-ID"))
    KP[i] = dict(id=i, punkt=fmt(r.get("Sachverhalt")), bewertung=fmt(r.get("Typ")),
                 vorgehen=fmt(r.get("Vorschlag")), rolle=fmt(r.get("Rolle")), status=fmt(r.get("Status")),
                 belege=fmt(r.get("Belege")), ersatz=fmt(r.get("Ersatzannahme")), quelle=SRC["register"],
                 ap=3, stand_ap1="")
for r in F_OFFEN:
    i = fmt(r.get("ID"))
    KP[i] = dict(id=i, punkt=fmt(r.get("Punkt")), bewertung="", vorgehen=fmt(r.get("Klärung durch")),
                 rolle="R4", status="offen", belege=fmt(r.get("Betroffene F-IDs")), ersatz="",
                 quelle=SRC["faktoren"], ap=5, stand_ap1="")

# Konsolidiertes Decision und Audit Log ist maßgeblich, sofern vorhanden
LOG_KI: list[dict] = []
P_STATUS: dict[str, str] = {}
LOG_RT: list[dict] = []
if SRC["log"]:
    wb_l = openpyxl.load_workbook(SRC["log"], data_only=True, read_only=True)
    for r in sheet_rows(wb_l, "Decision Log", "ID"):
        i = fmt(r.get("ID"))
        if not re.fullmatch(r"(D|AN)-\d{3}", i):
            continue
        n = int(i.split("-")[1])
        coll = DEC if i.startswith("D-") else ANN
        old = coll.get(i, {})
        coll[i] = dict(id=i, typ=fmt(r.get("Typ")), gegenstand=fmt(r.get("Gegenstand")),
                       begruendung=fmt(r.get("Begründung")), betroffen=fmt(r.get("Betroffene IDs")),
                       wirkung=fmt(r.get("Ergebniswirkung")), verantwortlich=fmt(r.get("Verantwortlich")),
                       pruefer=fmt(r.get("Prüfer")), status=fmt(r.get("Status")), quelle=SRC["log"],
                       datum=fmt(r.get("Datum")), herkunft=fmt(r.get("Quelle (Datei)")), v15=fmt(r.get("v15-Punkt")),
                       ap=old.get("ap", 4 if i.startswith("AN-") else (1 if n < 100 else 2 if n < 200 else 0)))
    for r in sheet_rows(wb_l, "Offene Punkte", "ID"):
        i = fmt(r.get("ID"))
        if re.fullmatch(r"P-\d{2}", i):
            P_STATUS[i] = fmt(r.get("Status"))
            continue
        if not re.fullmatch(r"K-\d{2,3}", i):
            continue
        n = int(i.split("-")[1])
        o = KP.get(i) or dict(id=i, punkt=fmt(r.get("Punkt")), bewertung="", vorgehen="", rolle=fmt(r.get("Rolle")),
                              belege="", ersatz="", quelle=SRC["log"], stand_ap1="",
                              ap=0 if n <= 7 else 1 if n < 100 else 3 if n < 200 else 5)
        o["status"] = fmt(r.get("Status")) or o.get("status", "")
        KP[i] = o
    LOG_KI = sheet_rows(wb_l, "KI-Nutzung", "ID")
    LOG_RT = [r for r in sheet_rows(wb_l, "Rückverfolgungstest", "Nr.") if re.fullmatch(r"\d+", fmt(r.get("Nr.")))]
S3_REL = docx_table(SRC["scope3"], "Kat.")

FAKTOREN = {fmt(r["F-ID"]): r for r in FAKT if fmt(r.get("F-ID")).startswith("F-")}
QUELL = {fmt(r["Q-ID"]): r for r in QUELLEN if fmt(r.get("Q-ID")).startswith("Q-")}
BELEG = {fmt(r["Beleg-ID"]): r for r in BELEGE if re.fullmatch(r"[BCDEGHW]-\d{2}", fmt(r.get("Beleg-ID")))}
AKT_BY_BELEG: dict[str, list[dict]] = defaultdict(list)
for r in AKT:
    AKT_BY_BELEG[fmt(r.get("Beleg-ID"))].append(r)

KNOWN |= {r["Nr."] for r in P_BEF}
KNOWN |= set(DEC) | set(ANN) | set(KP) | set(FAKTOREN) | set(QUELL) | set(BELEG)

# Rückverweise Beleg -> Register-Objekte
MENTION: dict[str, set[str]] = defaultdict(set)
for coll in (DEC, ANN, KP):
    for i, o in coll.items():
        for m in ID_RE.findall(" ".join(fmt(v) for v in o.values() if not isinstance(v, Path))):
            if m in BELEG:
                MENTION[m].add(i)
for i, r in FAKTOREN.items():
    for m in ID_RE.findall(fmt(r.get("Belege (vorläufig)"))):
        if m in BELEG:
            MENTION[m].add(i)


def ids_sorted(ids) -> list[str]:
    def key(x):
        p, n = x.split("-", 1)
        return (p, int(re.sub(r"\D", "", n) or 0))
    return sorted(ids, key=key)


def ids_range(coll: dict, lo: int, hi: int, prefix: str) -> list[str]:
    return ids_sorted(i for i in coll if i.startswith(prefix + "-") and lo <= int(i.split("-")[1]) <= hi)


# --------------------------------------------------------------------------- #
# Arbeitspakete
# --------------------------------------------------------------------------- #
APS = [
    dict(nr=0, titel="Start und Klärung", rolle="R1", phase=1,
         ziel="Gemeinsame Ausgangslage, Rollen verteilt, Klärungsfragen an die Lehrperson gestellt",
         input="Kontextdatei, Abschnitt 12",
         schritte=["Rollen besetzen", "Ordnerstruktur anlegen", "K-01 bis K-07 bewerten",
                   "Anfrage zu K-01 (Bilanzjahr) und K-06 (Abgabetermin); laut D-203 nur dokumentiert"],
         output="Rollentabelle, Liste offener Punkte mit Verantwortlichen",
         abnahme="Alle Rollen besetzt, Anfrage verschickt",
         rel=ids_range(KP, 1, 7, "K") + ids_range(DEC, 201, 299, "D"),
         docs=[SRC["rollen"], SRC["anfragen"], SRC["plan"]]),
    dict(nr=1, titel="Organisationsgrenze", rolle="R2", phase=1, artefakt="A1",
         ziel="Begründeter, einheitlich angewandter Konsolidierungsansatz",
         input="W-13, W-17, H-03, B-03, C-04, D-01, H-19, E-01, E-06, H-11, W-14, Folien 35 bis 38, 62",
         schritte=["Einheitenliste vollständig erstellen", "Je Einheit FC und OC anhand der Rechte prüfen",
                   "Konsolidierungsansatz wählen und begründen", "Einbeziehungsquote je Einheit festlegen",
                   "Für Einheiten mit 0 % Scope 3 (3.8, 3.13, 3.15) prüfen",
                   "Sensitivität der alternativen Ansätze qualitativ beschreiben"],
         output="Boundary-Tabelle, Entscheidungen im Decision Log",
         abnahme="Jede Einheit hat Quote, Begründung und Belegverweis; Prüfung durch R6",
         rel=ids_range(DEC, 1, 99, "D") + ids_range(KP, 2, 12, "K") + ["Index Einheiten"],
         docs=[SRC["boundary"]]),
    dict(nr=2, titel="Belegscreening", rolle="R3", phase=2,
         ziel="Jeder der 96 Belege ist geprüft und klassifiziert",
         input="Studentenpaket, Boundary-Tabelle",
         schritte=["Je Beleg Prüfpunkte P1 bis P7", "Rechnungsempfänger, Vertragsbezug, Leistungszeitraum festhalten",
                   "Auffälligkeiten notieren", "Entscheidung: einbeziehen, teilweise einbeziehen, ausschließen"],
         output="Belegregister", abnahme="96 von 96 Belegen mit Entscheidung; jeder Ausschluss mit D-ID",
         rel=ids_range(DEC, 101, 199, "D") + ["Belegindex"], docs=[SRC["register"]]),
    dict(nr=3, titel="Aktivitätsdatenregister", rolle="R3", phase=2, artefakt="A2",
         ziel="Alle einbezogenen Aktivitätsdaten mit Einheit, Zeitraum und Belegbezug",
         input="Belegregister, Excel-Vorlage als Kopie",
         schritte=["Werte aus Belegen extrahieren", "Plausibilisieren (Einheit, Dezimalstellen, Zählerstand, Vorjahr, Gutschrift, Storno, Korrektur)",
                   "Fremdanteile abziehen", "Zeiträume auf 2024 abgrenzen", "In die Vorlagenkopie übertragen",
                   "Blätter ohne Eingabestruktur (3.8, 3.10, 3.14) ergänzen oder Nichtanwendbarkeit begründen"],
         output="Befülltes Dateneingabesheet, Aktivitätsregister",
         abnahme="Jede Zeile hat A-ID, Beleg-ID, Einheit, Status mindestens erfasst",
         formel=r"$$A_{2024} = A_{\text{Beleg}} \cdot \frac{t_{\text{Überlappung mit 2024}}}{t_{\text{Leistungszeitraum}}}$$",
         rel=ids_range(KP, 101, 199, "K"), docs=[SRC["register"], VORLAGE]),
    dict(nr=4, titel="Lücken, Hochrechnungen und Proxys", rolle="R3", phase=3,
         ziel="Jede Datenlücke ist geschlossen oder begründet ausgeschlossen",
         input="Aktivitätsregister, Folien 56 und 57",
         schritte=["Lücken identifizieren", "Methode nach Rangfolge wählen (Primärdaten, Hochrechnung, Proxy oder spend-based, Ausschluss)",
                   "Bei Wärme saisonale Hochrechnung", "Unsicherheit je Annahme abschätzen"],
         output="Annahmen mit AN-ID im Decision Log", abnahme="Keine Lücke ohne AN-ID oder D-ID",
         formel=r"$$\hat{A}_{\text{Jahr}} = \frac{A_{\text{gemessen}}}{\sum_{m \in M_{\text{gemessen}}} s_m}, \quad \sum_{m=1}^{12} s_m = 1$$",
         rel=["Index Annahmen"], docs=[SRC["register"], SRC["anfragen"]]),
    dict(nr=5, titel="Emissionsfaktorregister", rolle="R4", phase=3, artefakt="A3",
         ziel="Für jede Aktivitätsart ein begründeter, versionierter Faktor",
         input="Aktivitätsregister, Faktorquellen (UBA, DEFRA/DESNZ, IEA, Lieferantenangaben, EEIO)",
         schritte=["GWP-Set festlegen und als D-ID dokumentieren (K-07)", "Je Aktivitätsart Faktor wählen",
                   "Prüfkriterien Folie 54: Einheit, Ort und Jahr, Systemgrenze, Gase und GWP, Quelle",
                   "Strom: LB und MB getrennt, Residualmix ohne zulässigen Nachweis",
                   "Vorkettenfaktoren 3.3 getrennt von Verbrennungsfaktoren"],
         output="Faktorregister", abnahme="Jeder Faktor mit Quelle, Version, Bezugsjahr, Systemgrenze, Einheit; geprüft durch R6",
         rel=["K-07"] + ids_range(KP, 201, 299, "K") + ["Index Faktoren", "Faktorquellen"],
         docs=[SRC["faktoren"], SRC["extern"]]),
    dict(nr=6, titel="Rechenmodell", rolle="R5", phase=4, artefakt="A4",
         ziel="Nachvollziehbare Berechnung von der Einzelzeile bis zur Scope-Summe",
         input="Aktivitätsregister, Faktorregister, Boundary-Tabelle",
         schritte=["Je A-ID: Aktivität, F-ID, Formel, Ergebnis in kg und t CO₂e, Einbeziehungsquote, Scope, Kategorie",
                   "Summen je Einheit, Scope, Kategorie", "Scope 2 LB und MB in getrennten Spalten",
                   "Keine fest eingetippten Ergebniswerte"],
         output="Rechenmodell (Excel)", abnahme="Stichprobe von mindestens 20 % der Zeilen von Hand nachgerechnet; alle Summen über Formeln",
         formel="$$E_i = A_i \\cdot EF_i \\cdot w_{\\text{Einheit}(i)}$$\n\n"
                "$$E_{\\text{gesamt, LB}} = E_{S1} + E_{S2,\\text{LB}} + E_{S3}, \\qquad E_{\\text{gesamt, MB}} = E_{S1} + E_{S2,\\text{MB}} + E_{S3}$$",
         rel=["Index Faktoren", "Index Einheiten", "Index Prüfbefunde"], docs=[SRC["modell"], SRC["pruefung"], VORLAGE]),
    dict(nr=7, titel="Vier-Augen-Prüfung und Audit Trail", rolle="R6", phase=4, artefakt="A5",
         ziel="Jeder Modellwert ist gegen den Beleg geprüft und rückverfolgbar",
         input="Aktivitätsregister, Rechenmodell, Originalbelege",
         schritte=["Zweitprüfer vergleicht jede Zeile mit dem PDF", "Status setzen, Abweichungen klären",
                   "Rückverfolgungstest: drei Ergebniswerte bis Beleg, Faktor und Annahme zurückverfolgen"],
         output="Prüfprotokoll, vollständiges Decision Log", abnahme="100 % der Zeilen geprüft oder ausgeschlossen",
         rel=["Vier-Augen-Matrix", "Belegindex", "Index Prüfbefunde", "Rückverfolgungstest"], docs=[SRC["register"], SRC["pruefung"]]),
    dict(nr=8, titel="Datenqualität und Unsicherheit", rolle="R6", phase=5,
         ziel="Qualität je Position sichtbar, Unsicherheit des Ergebnisses beschrieben",
         input="Rechenmodell, Pedigree-Matrix (Folie 59)",
         schritte=["Schwellen der Skala 1 bis 5 vorab festlegen", "Je Position fünf Dimensionen bewerten",
                   "Sensitivität für die größten Positionen und alle Proxys"],
         output="Qualitätsmatrix, Sensitivitätstabelle", abnahme="Alle Positionen mit fünf Einzelwerten; Sensitivität Top 5",
         rel=["Index Annahmen"], docs=[]),
    dict(nr=9, titel="Auswertung, Hotspots und Maßnahmen", rolle="R7", phase=5,
         ziel="Interpretierbares Ergebnis mit Prioritäten", input="Rechenmodell, Qualitätsmatrix",
         schritte=["Ergebnis nach Scope, Kategorie, Einheit, Standort", "Hotspots aus Höhe und Unsicherheit",
                   "Intensitäten bilden (H-12)", "Maßnahmenansätze nach vier Hebelfeldern (Folie 47)",
                   "Inventar, Ziel, Maßnahme und Claim trennen"],
         output="Auswertungstabellen und Grafiken", abnahme="Hotspots begründet, Maßnahmen je Hotspot mit Prüfhinweis",
         formel=r"$$I_{\text{Beschäftigte}} = \frac{E_{\text{gesamt}}}{320}, \qquad I_{\text{Studierende}} = \frac{E_{\text{gesamt}}}{4.350}$$",
         rel=["H-12"], docs=[]),
    dict(nr=10, titel="Projektbericht", rolle="R7", phase=6, artefakt="A6",
         ziel="Bericht nach Gliederung, jede Zahl mit Verweis auf das Modell", input="Modell, Register, Decision Log",
         schritte=["Gliederung 1 bis 13 nach Projektanweisung", "Limitationen offen benennen", "Konsistenzprüfung gegen Modell"],
         output="Projektbericht", abnahme="Konsistenzprüfung Bericht gegen Modell", rel=["00_Abgabecheckliste"], docs=[]),
    dict(nr=11, titel="Präsentation", rolle="R7", phase=6, artefakt="A7",
         ziel="Präsentation in 10 Minuten mit Defense-Vorbereitung", input="Bericht, Modell",
         schritte=["Aufbau nach Abschnitt 7 der Projektanweisung", "Fragenkatalog für die Defense", "Probelauf mit Zeitnahme"],
         output="Folien, Fragenkatalog", abnahme="Probelauf unter 10 Minuten; Folien konsistent mit Modell",
         rel=["00_Abgabecheckliste"], docs=[]),
]
KRITISCH = {1, 2, 3, 6, 7}
ROLLE_NOTE = {"R1": "R1 Projektleitung", "R2": "R2 Boundary", "R3": "R3 Datenerhebung", "R4": "R4 Faktoren",
              "R5": "R5 Modell", "R6": "R6 Qualitätssicherung", "R7": "R7 Bericht und Präsentation"}


def ap_note(n: int) -> str:
    ap = next(a for a in APS if a["nr"] == n)
    return f"AP {n:02d} {ap['titel']}"


KNOWN |= {ap_note(a["nr"]) for a in APS}

# --------------------------------------------------------------------------- #
# Notizen schreiben
# --------------------------------------------------------------------------- #
def gen_aps() -> None:
    for ap in APS:
        n = ap["nr"]
        rel_links = []
        for x in ap["rel"]:
            rel_links.append(f"[[{x}]]")
        docs = [f"- {flink(d)}" for d in ap["docs"] if d is not None and Path(d).exists()]
        body = [f"# AP {n}: {ap['titel']}", "",
                table(["Feld", "Inhalt"], [
                    ["Status", AP_STATUS[n]], ["Rolle", f"[[{ROLLE_NOTE[ap['rolle']]}]]"],
                    ["Phase", str(ap["phase"])], ["Artefakt", ap.get("artefakt", "")],
                    ["Kritischer Pfad", "ja" if n in KRITISCH else "nein"],
                    ["Ziel", cell(ap["ziel"])], ["Input", cell(ap["input"])], ["Output", cell(ap["output"])],
                    ["Abnahme", cell(ap["abnahme"])]]),
                "", "## Schritte", ""]
        body += [f"{i}. {link(s)}" for i, s in enumerate(ap["schritte"], 1)]
        if ap.get("formel"):
            body += ["", "## Formel", "", ap["formel"]]
        body += ["", "## Verknüpfte Notizen", "", " · ".join(rel_links) or "keine"]
        body += ["", "## Dokumente", ""] + (docs or ["noch keine"])
        nav = []
        if n > 0:
            nav.append(f"← [[{ap_note(n-1)}]]")
        nav.append("[[00_Start|Start]]")
        if n < 11:
            nav.append(f"[[{ap_note(n+1)}]] →")
        body += ["", " · ".join(nav)]
        write_note(f"01_Arbeitspakete/{ap_note(n)}.md",
                   dict(typ="arbeitspaket", ap=n, titel=ap["titel"], status=AP_STATUS[n],
                        rolle=f"[[{ROLLE_NOTE[ap['rolle']]}]]", phase=n and ap["phase"] or 1,
                        kritischer_pfad=n in KRITISCH,
                        tags=["typ/arbeitspaket", f"status/{slug(AP_STATUS[n].split(',')[0])}", f"phase/{ap['phase']}"]),
                   "\n".join(body))


def gen_register_obj(kind: str, coll: dict) -> None:
    folder = {"D": "02_Entscheidungen", "AN": "03_Annahmen", "K": "04_Klaerungspunkte"}[kind]
    for i in ids_sorted(coll):
        o = coll[i]
        if kind == "K":
            title = o["punkt"]
            st = status_klasse(o["status"])
            rows = [["Punkt", cell(o["punkt"])], ["Typ oder Bewertung", cell(o["bewertung"])],
                    ["Vorgehen oder Vorschlag", cell(o["vorgehen"])], ["Belege oder F-IDs", cell(o["belege"])],
                    ["Ersatzannahme", cell(o["ersatz"])], ["Rolle", cell(o["rolle"])],
                    ["Status", cell(o["status"])], ["Stand nach AP 1", cell(o["stand_ap1"])]]
            tags = ["typ/klaerungspunkt", f"status/{st}"]
        else:
            title = o["gegenstand"]
            st = slug(o["status"].split(" ")[0]) if o["status"] else "offen"
            rows = [["Typ", cell(o["typ"])], ["Datum", cell(o["datum"])], ["Gegenstand", cell(o["gegenstand"])],
                    ["Begründung", cell(o["begruendung"])], ["Betroffene IDs", cell(o["betroffen"])],
                    ["Ergebniswirkung", cell(o["wirkung"])], ["Verantwortlich", cell(o["verantwortlich"])],
                    ["Prüfer", cell(o["pruefer"])], ["Status", cell(o["status"])],
                    ["Herkunft", cell(o.get("herkunft", ""))], ["v15-Punkt", cell(o.get("v15", ""))]]
            tags = [f"typ/{'entscheidung' if kind == 'D' else 'annahme'}", f"status/{st}",
                    f"art/{slug(o['typ'].split(' ')[0])}"]
        rows = [r for r in rows if r[1]]
        short = re.sub(r"\s+", " ", title)[:80]
        body = [f"# {i} {short}", "", stand_hinweis(o["quelle"]), table(["Feld", "Inhalt"], rows), "",
                f"Arbeitspaket: [[{ap_note(o['ap'])}]]"]
        bel = ids_sorted({m for m in ID_RE.findall(" ".join(r[1] for r in rows)) if m in BELEG})
        if bel:
            body += ["", "## Belege", ""] + [f"- [[{b}]] {fmt(BELEG[b].get('Titel'))}" for b in bel]
        write_note(f"{folder}/{i}.md",
                   dict(id=i, typ={"D": "entscheidung", "AN": "annahme", "K": "klaerungspunkt"}[kind],
                        titel=short, aliases=[f"{i} {short}"], status=o["status"],
                        ap=f"[[{ap_note(o['ap'])}]]", quelle=rel(o["quelle"]) if o["quelle"] else "",
                        tags=tags),
                   "\n".join(body))


def gen_index_obj() -> None:
    # Entscheidungen
    rows = [[f"[[{i}]]", cell(DEC[i]["typ"]), cell(DEC[i]["gegenstand"]), cell(DEC[i]["status"]),
             f"[[{ap_note(DEC[i]['ap'])}]]"] for i in ids_sorted(DEC)]
    write_note("02_Entscheidungen/Index Entscheidungen.md",
               dict(typ="index", tags=["typ/index"]),
               "# Index Entscheidungen\n\n"
               "ID-Bereiche: D-001 ff. Boundary (AP 1), D-101 ff. Register (AP 2/3), D-201 ff. Projektsteuerung.\n\n"
               + table(["ID", "Typ", "Gegenstand", "Status", "AP"], rows))
    rows = [[f"[[{i}]]", cell(ANN[i]["typ"]), cell(ANN[i]["gegenstand"]), cell(ANN[i]["betroffen"]),
             cell(ANN[i]["wirkung"])] for i in ids_sorted(ANN)]
    write_note("03_Annahmen/Index Annahmen.md", dict(typ="index", tags=["typ/index"]),
               "# Index Annahmen\n\nAN-101 ff. aus dem Register (AP 2/3), AN-201 ff. Ersatzannahmen der Projektsteuerung (D-203).\n\n"
               + table(["ID", "Typ", "Annahme", "Bezug", "Wirkung"], rows))
    offen = [i for i in ids_sorted(KP) if status_klasse(KP[i]["status"]) == "offen"]
    rows = [[f"[[{i}]]", cell(KP[i]["punkt"]), cell(KP[i]["rolle"]), cell(KP[i]["status"])] for i in ids_sorted(KP)]
    write_note("04_Klaerungspunkte/Index Klärungspunkte.md", dict(typ="index", tags=["typ/index"]),
               "# Index Klärungspunkte\n\n"
               "K-01 bis K-07 Projektsteuerung, K-08 bis K-12 Boundary, K-101 ff. Register, K-201 ff. Faktorregister.\n\n"
               f"## Offen ({len(offen)})\n\n" + ("\n".join(f"- [[{i}]] {oneline(KP[i]['punkt'], 100)}" for i in offen) or "keine")
               + "\n\n## Alle\n\n" + table(["ID", "Punkt", "Rolle", "Status"], rows))


def gen_einheiten() -> None:
    rows_idx = []
    for k, name in enumerate(EINHEIT_NOTES):
        e = B_EINH[k] if k < len(B_EINH) else {}
        b = B_TAB[k] if k < len(B_TAB) else {}
        if not e and not b:
            continue
        einb = b.get("Einbeziehung", "")
        belege = [i for i in ids_sorted(BELEG) if PREFIX[i[0]][0] == name]
        struktur = ID_RE.findall(e.get("Strukturbelege", ""))
        rows = [["Rechtsbeziehung der HWG", cell(e.get("Rechtsbeziehung der HWG", ""))],
                ["Quote", cell(b.get("Quote", e.get("Quote", "")))], ["Belegordner", cell(e.get("Belegordner", ""))],
                ["Strukturbelege", cell(e.get("Strukturbelege", ""))],
                ["Financial Control", cell(b.get("FC ja/nein + Beleg", ""))],
                ["Operational Control", cell(b.get("OC ja/nein + Beleg", ""))],
                ["Gewählter Ansatz", cell(b.get("Gewählter Ansatz", ""))], ["Einbeziehung", cell(einb)],
                ["Scope-3-Folge", cell(b.get("Scope-3-Folge", ""))], ["Entscheidung", cell(b.get("D-ID", ""))]]
        body = [f"# {e.get('Einheit', name)}", "", stand_hinweis(SRC["boundary"]), table(["Feld", "Inhalt"], rows)]
        if belege:
            body += ["", f"## Belege dieser Einheit ({len(belege)})", "",
                     table(["Beleg", "Titel", "Entscheidung", "Status"],
                           [[f"[[{i}]]", cell(BELEG[i].get("Titel")), cell(BELEG[i].get("Entscheidung")),
                             cell(BELEG[i].get("Status"))] for i in belege])]
        einb_tag = "einbezogen" if einb.startswith("100") else ("ausserhalb" if einb.startswith("0") else "teilweise")
        write_note(f"05_Einheiten/{name}.md",
                   dict(typ="einheit", titel=e.get("Einheit", name), quote=b.get("Quote", ""), ansatz=b.get("Gewählter Ansatz", ""),
                        einbeziehung=einb, d_id=b.get("D-ID", ""),
                        tags=["typ/einheit", f"einbeziehung/{einb_tag}"]),
                   "\n".join(body))
        rows_idx.append([f"[[{name}]]", cell(b.get("Quote", "")), cell(b.get("Gewählter Ansatz", "")),
                         cell(einb), cell(b.get("Scope-3-Folge", "")), cell(b.get("D-ID", ""))])
    formel = (r"$$E_{\text{Einheit, konsolidiert}} = w_{\text{Einheit}} \cdot E_{\text{Einheit}}, \quad "
              r"w \in \{0;\,1\} \text{ bei Kontrollansätzen}$$")
    write_note("05_Einheiten/Index Einheiten.md", dict(typ="index", tags=["typ/index"]),
               "# Index Einheiten (Boundary)\n\n" + stand_hinweis(SRC["boundary"]) +
               "\nGlobaler Ansatz: Operational Control ([[D-001]]).\n\n" + formel + "\n\n" +
               table(["Einheit", "Quote", "Ansatz", "Einbeziehung", "Scope-3-Folge", "D-ID"], rows_idx))


def gen_faktoren() -> None:
    keys = [("Rolle", "Rolle"), ("Aktivitätsart", "Aktivitätsart"), ("Scope / Kat.", "Scope oder Kategorie"),
            ("Belege (vorläufig)", "Belege (vorläufig)"), ("Einheit", "Einheit des Faktors"),
            ("Bezugsbasis", "Bezugsbasis"), ("Gase", "Gase"), ("GWP-Set", "GWP-Set"),
            ("Systemgrenze", "Systemgrenze"), ("LB/MB", "LB oder MB"), ("Geografie", "Geografie"),
            ("Bezugsjahr", "Bezugsjahr"), ("Quelle", "Quelle"), ("Fundstelle", "Fundstelle"),
            ("Version / Stand", "Version oder Stand"), ("Link", "Link"), ("Abrufdatum", "Abrufdatum"),
            ("Begründung und Hinweise", "Begründung und Hinweise"), ("Status", "Status"), ("Prüfer", "Prüfer")]
    idx = []
    for i in ids_sorted(FAKTOREN):
        r = FAKTOREN[i]
        rows = [[lab, cell(r.get(k))] for k, lab in keys if fmt(r.get(k))]
        rows.insert(5, ["Wert", "siehe Faktorregister (G5)"])
        art = fmt(r.get("Aktivitätsart"))
        body = [f"# {i} {art}", "", stand_hinweis(SRC["faktoren"]), table(["Feld", "Inhalt"], rows)]
        scope = fmt(r.get("Scope / Kat."))
        write_note(f"06_Faktoren/{i}.md",
                   dict(id=i, typ="faktor", titel=art, aliases=[f"{i} {art}"], rolle=fmt(r.get("Rolle")),
                        scope=scope, lb_mb=fmt(r.get("LB/MB")), gwp_set=fmt(r.get("GWP-Set")),
                        bezugsjahr=fmt(r.get("Bezugsjahr")), status=fmt(r.get("Status")),
                        tags=["typ/faktor", f"scope/{slug(scope.split(' ')[0]) if scope else 'offen'}",
                              f"status/{slug(fmt(r.get('Status')) or 'offen')}"]),
                   "\n".join(body))
        idx.append([f"[[{i}]]", cell(r.get("Rolle")), cell(art), cell(scope), cell(r.get("LB/MB")),
                    cell(r.get("GWP-Set")), cell(r.get("Bezugsjahr")), cell(r.get("Status"))])
    write_note("06_Faktoren/Index Faktoren.md", dict(typ="index", tags=["typ/index"]),
               "# Index Faktoren\n\n" + stand_hinweis(SRC["faktoren"]) +
               "\nOffene Punkte: " + ", ".join(f"[[{i}]]" for i in ids_range(KP, 201, 299, "K")) + "; GWP-Set: [[K-07]].\n\n"
               + table(["F-ID", "Rolle", "Aktivitätsart", "Scope", "LB/MB", "GWP-Set", "Bezugsjahr", "Status"], idx))
    # Quellen
    for q in ids_sorted(QUELL):
        r = QUELL[q]
        txt = fmt(r.get("Quelle"))
        url = fmt(r.get("Link"))
        write_note(f"06_Faktoren/Quellen/{q}.md",
                   dict(id=q, typ="quelle", titel=txt[:80], aliases=[f"{q} {txt[:60]}"], link=url,
                        tags=["typ/quelle"]),
                   f"# {q}\n\n{txt}\n\n" + (f"Link: <{url}>\n" if url else "") +
                   "\n## Verwendet in\n\n" + ("\n".join(
                       f"- [[{i}]]" for i in ids_sorted(FAKTOREN) if q in fmt(FAKTOREN[i].get('Quelle')) + fmt(FAKTOREN[i].get('Begründung und Hinweise'))) or "siehe Faktorregister"))
    modell = ARBEIT / "03_Modell"
    files = sorted(p for p in modell.rglob("*") if p.is_file() and not p.name.startswith(("~$", ".")))
    soll = []
    for r in SOLL_IST:
        dname = fmt(r.get("Datei in 03_Modell"))
        hit = next((p for p in files if p.name == dname), None)
        soll.append([cell(r.get("Nr.")), cell(r.get("Soll (Liste externer Daten)")),
                     flink(hit, hit.name, True) if hit else cell(dname), cell(r.get("Status"))])
    hilfs = [[cell(r.get("ID")), cell(r.get("Größe")), cell(r.get("Einheit")), cell(r.get("Quelle"))] for r in HILFS]
    body = ["# Faktorquellen", "", stand_hinweis(SRC["faktoren"]),
            "## Literaturquellen", "", "\n".join(f"- [[{q}]] {fmt(QUELL[q].get('Quelle'))[:140]}" for q in ids_sorted(QUELL)) or "keine",
            "", "## Soll-Ist der Ablage", "", table(["Nr.", "Soll", "Datei", "Status"], soll) if soll else "kein Abgleich vorhanden",
            "", "## Hilfsgrößen", "", table(["ID", "Größe", "Einheit", "Quelle"], hilfs) if hilfs else "keine",
            "", "## Dateien in 03_Modell", ""] + [f"- {flink(p, rel(p).replace('Arbeit/03_Modell/', ''))}" for p in files]
    write_note("06_Faktoren/Faktorquellen.md", dict(typ="index", tags=["typ/index", "typ/quelle"]), "\n".join(body))


def gen_rollen() -> None:
    for r in R_ROLLEN:
        name = r.get("Rolle", "")
        m = re.match(r"(R\d)", name)
        if not m:
            continue
        note = ROLLE_NOTE.get(m.group(1), name)
        pers = [f"[[{PERSONEN[k]}]]" for k in PERSONEN if k in r.get("Person", "")]
        aps = [ap_note(a["nr"]) for a in APS if a["rolle"] == m.group(1)]
        body = [f"# {name}", "", table(["Feld", "Inhalt"], [
            ["Verantwortung", cell(r.get("Verantwortung"))], ["Person", ", ".join(pers) or cell(r.get("Person"))],
            ["Prüfung durch", cell(r.get("Prüfung durch"))]]), "", "## Arbeitspakete", ""] + [f"- [[{a}]]" for a in aps]
        write_note(f"07_Rollen/{note}.md", dict(typ="rolle", titel=name, personen=pers, tags=["typ/rolle"]), "\n".join(body))
    for k, name in PERSONEN.items():
        rollen = [ROLLE_NOTE[rnr(r["Rolle"])] for r in R_ROLLEN if rnr(r.get("Rolle", "")) and k in r.get("Person", "")]
        bearb = [m["Gruppe"] for m in R_MATRIX if m.get("Bearbeiter") == k]
        pruef = [m["Gruppe"] for m in R_MATRIX if m.get("Prüfer") == k]
        body = [f"# {name} ({k})", "", "## Rollen", ""] + [f"- [[{x}]]" for x in rollen] + [
            "", "## Datenerhebung", "", f"Bearbeiter: {', '.join(bearb) or 'keine'}  ",
            f"Prüfer: {', '.join(pruef) or 'keine'}", "", "Siehe [[Vier-Augen-Matrix]]."]
        write_note(f"07_Rollen/{name}.md", dict(typ="person", kuerzel=k, rollen=[f"[[{x}]]" for x in rollen],
                                                tags=["typ/person"]), "\n".join(body))
    rows = [[cell(m.get("Gruppe")), cell(m.get("Belege")), cell(m.get("Anzahl")),
             f"[[{PERSONEN[m['Bearbeiter']]}]]" if m.get("Bearbeiter") in PERSONEN else cell(m.get("Bearbeiter")),
             f"[[{PERSONEN[m['Prüfer']]}]]" if m.get("Prüfer") in PERSONEN else cell(m.get("Prüfer"))] for m in R_MATRIX]
    write_note("07_Rollen/Vier-Augen-Matrix.md", dict(typ="index", tags=["typ/index", "typ/rolle"]),
               "# Vier-Augen-Matrix\n\n" + stand_hinweis(SRC["rollen"]) +
               "\nPrüfer und Bearbeiter einer Position sind nie identisch (G4, [[D-202]]).\n\n" +
               table(["Gruppe", "Belege", "Anzahl", "Bearbeiter", "Prüfer"], rows) +
               "\n\nBelege je Gruppe: Tabellenansicht [[Belege.base]], Ansichten D1 bis D3.")
    write_note("07_Rollen/Index Rollen.md", dict(typ="index", tags=["typ/index"]),
               "# Index Rollen\n\n" + stand_hinweis(SRC["rollen"]) + "\n" +
               table(["Rolle", "Verantwortung", "Person", "Prüfung durch"],
                     [[f"[[{ROLLE_NOTE[rnr(r['Rolle'])]}]]" if rnr(r["Rolle"]) else cell(r["Rolle"]),
                       cell(r.get("Verantwortung")), cell(r.get("Person")), cell(r.get("Prüfung durch"))] for r in R_ROLLEN])
               + "\n\nPersonen: " + " · ".join(f"[[{n}]]" for n in PERSONEN.values()) + " · [[Vier-Augen-Matrix]]")


def gen_belege() -> None:
    akt_cols = [("A-ID", "A-ID"), ("Scope", "Scope"), ("Kategorie", "Kategorie"), ("Aktivitätsart", "Aktivitätsart"),
                ("ME", "ME"), ("Methode", "Methode"), ("AN-ID", "AN-ID"), ("D-/K-ID", "D-/K-ID"), ("Status", "Status")]
    idx_by_folder: dict[str, list] = defaultdict(list)
    for i in ids_sorted(BELEG):
        r = BELEG[i]
        titel = fmt(r.get("Titel"))
        einheit, gruppe = PREFIX[i[0]]
        pdf = PDFS.get(i)
        akt = AKT_BY_BELEG.get(i, [])
        meta = [["Ordner", cell(r.get("Ordner"))], ["Dokumenttyp", cell(r.get("Dokumenttyp"))],
                ["Rechnungsempfänger", cell(r.get("Rechnungsempfänger"))], ["Rechnungsdatum", cell(r.get("Rechnungsdatum"))],
                ["Leistungszeitraum", cell(r.get("Leistungszeitraum"))], ["Bilanzjahr passt", cell(r.get("Bilanzjahr passt"))],
                ["Einheit laut Register", cell(r.get("Einheit laut Beleg (Boundary offen)"))],
                ["Auffälligkeit (P1 bis P7)", cell(r.get("Auffälligkeit (P1 bis P7)"))],
                ["Entscheidung", cell(r.get("Entscheidung"))], ["Scope/Kategorie", cell(r.get("Scope/Kategorie (vorläufig)"))],
                ["D-/AN-/K-ID", cell(r.get("D-/AN-/K-ID"))], ["Entwurf", cell(r.get("Entwurf"))],
                ["Bearbeiter", cell(r.get("Bearbeiter"))], ["Prüfer", cell(r.get("Prüfer"))], ["Status", cell(r.get("Status"))]]
        meta = [m for m in meta if m[1]]
        body = [f"# {i} {titel}", "", stand_hinweis(SRC["register"]),
                f"**Original:** {flink(pdf, 'PDF öffnen')}  ", f"**Einheit:** [[{einheit}]] · **Datengruppe:** {gruppe} · [[Belegindex]]",
                "", table(["Feld", "Inhalt"], meta)]
        if akt:
            body += ["", f"## Aktivitätszeilen ({len(akt)})", "", "Mengen und Werte stehen nur im Aktivitätsregister (G5).", "",
                     table([h for _, h in akt_cols], [[cell(a.get(k)) for k, _ in akt_cols] for a in akt])]
        ment = ids_sorted(MENTION.get(i, set()))
        if ment:
            body += ["", "## Erwähnt in", "", " · ".join(f"[[{m}]]" for m in ment)]
        if pdf:
            body += ["", "## Vorschau", "", f"![[{rel(pdf)}]]"]
        bearb, pruef = fmt(r.get("Bearbeiter")), fmt(r.get("Prüfer"))
        entsch = fmt(r.get("Entscheidung"))
        status = fmt(r.get("Status"))
        scope = fmt(r.get("Scope/Kategorie (vorläufig)"))
        write_note(f"08_Belege/Belege/{i}.md",
                   dict(id=i, typ="beleg", titel=titel, aliases=[f"{i} {titel}"], einheit=f"[[{einheit}]]",
                        ordner=fmt(r.get("Ordner")), datengruppe=gruppe, dokumenttyp=fmt(r.get("Dokumenttyp")),
                        rechnungsempfaenger=fmt(r.get("Rechnungsempfänger")),
                        leistungszeitraum=fmt(r.get("Leistungszeitraum")), entscheidung=entsch, scope=scope,
                        a_ids=[fmt(a.get("A-ID")) for a in akt], verweise=ment,
                        bearbeiter=f"[[{bearb}]]" if bearb in PERSONEN.values() else bearb,
                        pruefer=f"[[{pruef}]]" if pruef in PERSONEN.values() else pruef,
                        status=status, pdf=rel(pdf) if pdf else "",
                        tags=["typ/beleg", f"einheit/{slug(einheit.replace('Einheit ', ''))}", f"datengruppe/{gruppe}",
                              f"entscheidung/{slug(entsch.split(',')[0]) if entsch else 'offen'}",
                              f"status/{slug(status) if status else 'offen'}"]),
                   "\n".join(body))
        idx_by_folder[fmt(r.get("Ordner"))].append(
            [f"[[{i}]]", cell(titel), cell(entsch), cell(scope), cell(status), flink(pdf, "PDF", True)])
    cnt_e = Counter(fmt(r.get("Entscheidung")) for r in BELEG.values())
    cnt_s = Counter(fmt(r.get("Status")) for r in BELEG.values())
    missing = [i for i in BELEG if i not in PDFS]
    body = ["# Belegindex", "", stand_hinweis(SRC["register"]),
            f"Belege im Register: {len(BELEG)} · PDFs im Studentenpaket: {len(PDFS)}"
            + (f" · ohne PDF: {', '.join(missing)}" if missing else ""), "",
            "Tabellenansicht mit Filtern: [[Belege.base]]", "",
            "## Entscheidungen", "", table(["Entscheidung", "Anzahl"], [[cell(k), str(v)] for k, v in cnt_e.most_common()]),
            "", "## Prüfstatus", "", table(["Status", "Anzahl"], [[cell(k), str(v)] for k, v in cnt_s.most_common()])]
    for folder in sorted(idx_by_folder):
        body += ["", f"## {folder.replace('_', ' ')} ({len(idx_by_folder[folder])})", "",
                 table(["Beleg", "Titel", "Entscheidung", "Scope", "Status", "PDF"], idx_by_folder[folder])]
    if AUFGABE:
        body += ["", f"Aufgabenstellung: {flink(AUFGABE)}"]
    write_note("08_Belege/Belegindex.md", dict(typ="index", tags=["typ/index", "typ/beleg"]), "\n".join(body))

    cols = ["file.name", "titel", "einheit", "entscheidung", "scope", "bearbeiter", "pruefer", "status"]
    order = "\n".join(f"      - {c}" for c in cols)
    def view(name: str, flt: str | None) -> str:
        f = f"    filters:\n      and:\n        - '{flt}'\n" if flt else ""
        return f"  - type: table\n    name: {name}\n{f}    order:\n{order}\n"
    base = (f'filters:\n  and:\n    - file.inFolder("{VAULT_DIR}/08_Belege/Belege")\n'
            "properties:\n  titel:\n    displayName: Titel\n  einheit:\n    displayName: Einheit\n"
            "  entscheidung:\n    displayName: Entscheidung\n  scope:\n    displayName: Scope/Kategorie\n"
            "  bearbeiter:\n    displayName: Bearbeiter\n  pruefer:\n    displayName: Prüfer\n"
            "  status:\n    displayName: Status\nviews:\n"
            + view("Alle Belege", None)
            + view("Ausschlüsse", 'entscheidung.contains("ausschließen")')
            + view("Unter Vorbehalt", 'entscheidung.contains("Vorbehalt")')
            + view("Prüfung offen", 'status == "offen"')
            + view("D1 (B, C, D, E)", 'datengruppe == "D1"')
            + view("D2 (G)", 'datengruppe == "D2"')
            + view("D3 (H, W)", 'datengruppe == "D3"'))
    write_raw("08_Belege/Belege.base", base)
    reg = (f'filters:\n  or:\n    - file.inFolder("{VAULT_DIR}/02_Entscheidungen")\n'
           f'    - file.inFolder("{VAULT_DIR}/03_Annahmen")\n    - file.inFolder("{VAULT_DIR}/04_Klaerungspunkte")\n'
           "views:\n"
           "  - type: table\n    name: Alle\n    filters:\n      and:\n        - 'typ != \"index\"'\n    order:\n"
           "      - file.name\n      - typ\n      - titel\n      - status\n      - ap\n"
           "  - type: table\n    name: Klärungspunkte offen\n    filters:\n      and:\n        - 'typ == \"klaerungspunkt\"'\n"
           "        - 'file.hasTag(\"status/offen\")'\n    order:\n      - file.name\n      - titel\n      - status\n      - ap\n")
    write_raw("02_Entscheidungen/Register.base", reg)


def gen_pruefung() -> None:
    if not P_BEF:
        return
    idx = []
    for r in P_BEF:
        i = r["Nr."]
        befund = r.get("Befund", "")
        rows = [[k, cell(r.get(k, ""))] for k in ("Schwere", "Bereich", "Befund", "Bezug", "Ergebniswirkung", "Korrekturvorschlag")
                if r.get(k)]
        st = P_STATUS.get(i, "offen")
        rows.append(["Status (Decision und Audit Log)", cell(st)])
        schwere = r.get("Schwere", "")
        write_note(f"10_Pruefung/{i}.md",
                   dict(id=i, typ="pruefbefund", titel=oneline(befund, 80), aliases=[f"{i} {oneline(befund, 60)}"],
                        schwere=schwere, bereich=r.get("Bereich", ""), status=st,
                        ap="[[AP 07 Vier-Augen-Prüfung und Audit Trail]]",
                        tags=["typ/pruefbefund", f"schwere/{slug(schwere)}", f"status/{status_klasse(st)}"]),
                   f"# {i} {oneline(befund, 80)}\n\n" + stand_hinweis(SRC["pruefung"]) + "\n" + table(["Feld", "Inhalt"], rows)
                   + "\n\nArbeitspakete: [[AP 06 Rechenmodell]] · [[AP 07 Vier-Augen-Prüfung und Audit Trail]]")
        idx.append([f"[[{i}]]", cell(schwere), cell(r.get("Bereich")), cell(oneline(befund, 120)), cell(r.get("Bezug")), cell(st)])
    cnt = Counter(r.get("Schwere", "") for r in P_BEF)
    write_note("10_Pruefung/Index Prüfbefunde.md", dict(typ="index", tags=["typ/index", "typ/pruefbefund"]),
               "# Index Prüfbefunde Rechenmodell\n\n" + stand_hinweis(SRC["pruefung"]) +
               f"\nRechenmodell: {flink(SRC['modell'])}\n\nBefunde: " + ", ".join(f"{v} {k}" for k, v in cnt.most_common()) + "\n\n"
               + table(["Nr.", "Schwere", "Bereich", "Befund", "Bezug", "Status"], idx)
               + "\n\nDer Erledigungsstand wird unter der Zeile AUTO ENDE der jeweiligen Notiz festgehalten.")


def gen_log_extras() -> None:
    if S3_REL:
        rows = [[cell(r.get("Kat.")), cell(r.get("Bezeichnung")), cell(r.get("Belege im Datenraum")),
                 cell(r.get("Entscheidung")), cell(r.get("Methode")), cell(r.get("IDs"))] for r in S3_REL]
        write_note("09_Dokumente/Scope-3-Relevanz.md", dict(typ="index", tags=["typ/index", "scope/3"]),
                   "# Scope-3-Relevanz (15 Kategorien)\n\n" + stand_hinweis(SRC["scope3"]) +
                   "\nEmissionswerte stehen im Rechenmodell (G5).\n\n" +
                   table(["Kat.", "Bezeichnung", "Belege", "Entscheidung", "Methode", "IDs"], rows))
    if LOG_KI:
        rows = [[cell(r.get("ID")), cell(r.get("Werkzeug")), cell(r.get("Zweck")), cell(r.get("Art der Prüfung")),
                 cell(r.get("Status"))] for r in LOG_KI]
        write_note("02_Entscheidungen/KI-Nutzung.md", dict(typ="index", tags=["typ/index", "art/ki"]),
                   "# KI-Nutzung (G9)\n\n" + stand_hinweis(SRC["log"]) + "\n" +
                   table(["ID", "Werkzeug", "Zweck", "Prüfung", "Status"], rows))
    if LOG_RT:
        rows = [[cell(r.get("Nr.")), cell(r.get("Zeile Berechnung")), cell(r.get("Beleg und Stelle")),
                 cell(r.get("F-ID und Quelle")), cell(r.get("Annahmen")), cell(r.get("Prüfer (R6)")),
                 cell(r.get("Ergebnis"))] for r in LOG_RT]
        write_note("10_Pruefung/Rückverfolgungstest.md", dict(typ="index", tags=["typ/index", "typ/pruefbefund"]),
                   "# Rückverfolgungstest (AP 7, C10)\n\n" + stand_hinweis(SRC["log"]) + "\n" +
                   table(["Nr.", "Zeile", "Beleg und Stelle", "Faktor", "Annahmen", "Prüfer", "Ergebnis"], rows))


def gen_dokumente() -> None:
    lines = ["# Arbeitsdokumente", "", "Maßgebliche Fassungen (jeweils neueste Version außerhalb von 99_Archiv):", ""]
    labels = {"plan": "Projektplan", "rollen": "Rollen und offene Punkte", "anfragen": "Anfragen an Dritte",
              "boundary": "Boundary (A1)", "register": "Beleg- und Aktivitätsregister (A2)",
              "faktoren": "Faktorregister (A3)", "extern": "Externe Daten",
              "modell": "Rechenmodell (A4)", "pruefung": "Prüfprotokoll Rechenmodell (A5)",
              "log": "Decision und Audit Log (maßgeblich für D, AN, K)", "scope3": "Scope-3-Relevanzprüfung",
              "pruefhilfen": "Prüfhilfen Schritt 1", "restarbeiten": "Restarbeiten nach v15"}
    lines += [table(["Dokument", "Datei"], [[labels[k], flink(v, v.name, True) if v else "nicht vorhanden"]
                                            for k, v in SRC.items()])]
    lines += ["", "## Vorgaben", "",
              f"- Aufgabenstellung v15: {flink(AUFGABE)}", f"- Kick-off-Folien: {flink(KICKOFF)}",
              f"- Excel-Vorlage (Original, unverändert lassen, G10): {flink(VORLAGE if VORLAGE.exists() else None)}"]
    for sub in ("04_Bericht", "05_Praesentation"):
        d = ARBEIT / sub
        fs = sorted(p for p in d.glob("*") if p.is_file() and not p.name.startswith(("~$", "."))) if d.exists() else []
        lines += ["", f"## {sub}", ""] + ([f"- {flink(p, p.name)}" for p in fs] or ["noch leer"])
    arch = ARBEIT / "99_Archiv"
    fs = sorted(p for p in arch.glob("*") if p.is_file() and not p.name.startswith(("~$", "."))) if arch.exists() else []
    lines += ["", "## Archiv", ""] + ([f"- {flink(p, p.name)}" for p in fs] or ["leer"])
    write_note("09_Dokumente/Arbeitsdokumente.md", dict(typ="index", tags=["typ/index", "typ/dokument"]), "\n".join(lines))


def gen_regeln() -> None:
    g = [("G1", "Boundary vor Rechnung", "Kein Wert wird berechnet, bevor AP 1 freigegeben ist"),
         ("G2", "Jeder Wert hat eine Beleg-ID", "Ohne Beleg nur als dokumentierte Annahme mit AN-ID"),
         ("G3", "Ordner ist kein Nachweis", "Zugehörigkeit nur über Rechnungsempfänger, Vertrag, Leistungszeitraum"),
         ("G4", "Vier-Augen-Prinzip", "Jeder übertragene Wert wird von einer zweiten Person gegen das PDF geprüft"),
         ("G5", "Ein Wert, eine Stelle", "Werte nur im Aktivitätsregister; Modell, Bericht und Vault verweisen darauf"),
         ("G6", "Einheiten explizit", "Jede Zahl trägt eine Einheit; Umrechnungen als Formel im Modell"),
         ("G7", "Keine Scheingenauigkeit", "Rechnen mit voller Genauigkeit, berichten gerundet"),
         ("G8", "Brutto bleibt Brutto", "Keine Verrechnung von Kompensation, Zertifikaten, vermiedenen Emissionen"),
         ("G9", "KI prüfen und dokumentieren", "Jede relevante KI-Nutzung im Decision Log; jede KI-Zahl verifiziert"),
         ("G10", "Originale unverändert", "Arbeit nur in Kopien; Studentenpaket und Vorlage bleiben unberührt")]
    ids = [("Beleg", "vorgegeben", "G-12"), ("Aktivitätszeile", "A-<Scope>-<lfd. Nr.>", "A-2-004"),
           ("Emissionsfaktor", "F-<lfd. Nr.>", "F-017"), ("Entscheidung", "D-<lfd. Nr.>", "D-003"),
           ("Annahme oder Proxy", "AN-<lfd. Nr.>", "AN-008"), ("Offener Punkt", "K-<lfd. Nr.>", "K-01")]
    st = [("offen", "noch nicht bearbeitet"), ("erfasst", "Bearbeiter hat erfasst"),
          ("geprüft", "Zweitprüfer hat gegen Beleg bestätigt"), ("Abweichung", "Zweitprüfer hat Fehler gefunden"),
          ("ausgeschlossen", "bewusst nicht in der Bilanz, mit D-ID begründet")]
    bereiche = [("D-001 ff.", "Boundary, AP 1"), ("D-101 ff., AN-101 ff., K-101 ff.", "Register, AP 2 und 3"),
                ("D-201 ff., AN-201 ff.", "Projektsteuerung"), ("K-01 bis K-07", "Projektsteuerung, AP 0"),
                ("K-08 bis K-12", "Boundary"), ("K-201 ff.", "Faktorregister, AP 5")]
    body = ["# Projektregeln", "", "## Arbeitsprinzipien", "", table(["Nr.", "Prinzip", "Konsequenz"], [list(x) for x in g]),
            "", "## ID-Systematik", "", table(["Objekt", "Format", "Beispiel"], [[a, b.replace("<", "&lt;"), c] for a, b, c in ids]),
            "", "## ID-Bereiche", "", table(["Bereich", "Verwendung"], [list(x) for x in bereiche]),
            "", "## Prüfstatus", "", table(["Status", "Bedeutung"], [list(x) for x in st]),
            "", "## Dateikonvention", "", "`<Nr>_<Inhalt>_v<Version>_<JJJJ-MM-TT>`, alte Versionen nach `Arbeit/99_Archiv`."]
    write_note("00_Projektregeln.md", dict(typ="regeln", tags=["typ/regeln"]), "\n".join(body))
    checks = ["C1 Konsolidierungsansatz gewählt, begründet, auf alle Einheiten angewandt",
              "C2 Alle 96 Belege im Belegregister mit Entscheidung", "C3 Jeder Ausschluss mit D-ID begründet",
              "C4 Jede Aktivitätszeile mit Beleg-ID oder AN-ID", "C5 Jede Aktivitätszeile im Status geprüft",
              "C6 Jeder Faktor mit Quelle, Version, Bezugsjahr, Systemgrenze, GWP-Set",
              "C7 Scope 2 LB und MB getrennt ausgewiesen, nicht addiert", "C8 Alle 15 Scope-3-Kategorien geprüft",
              "C9 Pedigree-Bewertung und Sensitivität vorhanden", "C10 Rückverfolgungstest dokumentiert",
              "C11 KI-Nutzung im Decision Log dokumentiert", "C12 Jede Zahl in Bericht und Präsentation stimmt mit dem Modell überein",
              "C13 Ergebnisse gerundet ohne Scheingenauigkeit", "C14 Inventar, Ziel, Maßnahme und Claim getrennt",
              "C15 Quellenverzeichnis vollständig", "C16 Präsentation unter 10 Minuten geprobt"]
    write_note("00_Abgabecheckliste.md", dict(typ="checkliste", tags=["typ/checkliste"]),
               "# Abgabecheckliste\n\nDie Häkchen unten werden beim Neuaufbau nicht überschrieben.",
               user_default="\n\n" + "\n".join(f"- [ ] {c}" for c in checks) + "\n")


def gen_start() -> None:
    akt_scope = Counter(fmt(a.get("Scope")) for a in AKT)
    akt_status = Counter(fmt(a.get("Status")) for a in AKT)
    offen = [i for i in ids_sorted(KP) if status_klasse(KP[i]["status"]) == "offen"]
    ap_rows = [[f"[[{ap_note(a['nr'])}]]", f"[[{ROLLE_NOTE[a['rolle']]}]]", str(a["phase"]),
                AP_STATUS[a["nr"]], "ja" if a["nr"] in KRITISCH else ""] for a in APS]
    body = ["# CCF HWG Ludwigshafen 2024", "",
            "Modul BNM572, Teilmodul CCF, WiSe 2026/27. Bilanzjahr 2024 ([[D-201]]), Operational Control ([[D-001]]).", "",
            f"Stand des Vaults: {TODAY}. Quellen: {flink(SRC['register'], 'Register')}, {flink(SRC['boundary'], 'Boundary')}, "
            f"{flink(SRC['faktoren'], 'Faktorregister') if SRC['faktoren'] else 'Faktorregister fehlt'}.", "",
            "## Navigation", "",
            table(["Bereich", "Einstieg"], [
                ["Regeln", "[[00_Projektregeln]] · [[00_Abgabecheckliste]]"],
                ["Arbeitspakete", " · ".join(f"[[{ap_note(a['nr'])}\\|AP {a['nr']}]]" for a in APS)],
                ["Organisationsgrenze", "[[Index Einheiten]]"],
                ["Belege", "[[Belegindex]] · [[Belege.base]]"],
                ["Entscheidungen", f"[[Index Entscheidungen]] ({len(DEC)})"],
                ["Annahmen", f"[[Index Annahmen]] ({len(ANN)})"],
                ["Klärungspunkte", f"[[Index Klärungspunkte]] ({len(KP)}, davon offen {len(offen)})"],
                ["Faktoren", f"[[Index Faktoren]] ({len(FAKTOREN)}) · [[Faktorquellen]]"],
                ["Rollen", "[[Index Rollen]] · [[Vier-Augen-Matrix]]"],
                ["Modell und Prüfung", f"{flink(SRC['modell'], 'Rechenmodell', True)} · [[Index Prüfbefunde]] ({len(P_BEF)})"
                 + (" · [[Rückverfolgungstest]]" if LOG_RT else "")],
                ["Log", f"{flink(SRC['log'], 'Decision und Audit Log', True)} · [[KI-Nutzung]]" if SRC["log"] else "nicht vorhanden"],
                ["Scope 3", "[[Scope-3-Relevanz]]" if S3_REL else "nicht vorhanden"],
                ["Dokumente", "[[Arbeitsdokumente]]"],
                ["Abfragen", "[[Belege.base]] · [[Register.base]]"]]),
            "", "## Arbeitspakete", "", table(["AP", "Rolle", "Phase", "Status", "Kritischer Pfad"], ap_rows),
            "", "## Kennzahlen", "",
            table(["Kennzahl", "Wert"], [
                ["Belege", str(len(BELEG))], ["Aktivitätszeilen", str(len(AKT))]]
                + [[f"Aktivitätszeilen Scope {k}", str(v)] for k, v in sorted(akt_scope.items())]
                + [[f"Aktivitätszeilen Status {k}", str(v)] for k, v in akt_status.most_common()]),
            "", f"## Offene Klärungspunkte ({len(offen)})", ""]
    body += [f"- [[{i}]] {oneline(KP[i]['punkt'])}" for i in offen] or ["keine"]
    body += ["", "## Zeitplan relativ zum Abgabetag T", "",
             table(["Phase", "Arbeitspakete", "Zeitraum", "Meilenstein"], [
                 ["1", "AP 0, AP 1", "T−21 bis T−19", "Boundary freigegeben"],
                 ["2", "AP 2, AP 3", "T−19 bis T−13", "Belegregister vollständig, Aktivitätsregister erfasst"],
                 ["3", "AP 4, AP 5", "T−15 bis T−11", "Lücken geschlossen, Faktoren freigegeben"],
                 ["4", "AP 6, AP 7", "T−11 bis T−8", "Modell gerechnet, 100 % geprüft"],
                 ["5", "AP 8, AP 9", "T−8 bis T−6", "Qualität, Hotspots, Maßnahmen"],
                 ["6", "AP 10, AP 11", "T−6 bis T−1", "Bericht und Präsentation, Probelauf"]]),
             "", "Abgabetermin offen ([[K-06]]), Arbeitsannahme [[AN-201]].",
             "", "## Rechenkern", "",
             "$$E_i = A_i \\cdot EF_i \\cdot w_{\\text{Einheit}(i)}$$", "",
             "$$E_{\\text{gesamt, LB}} = E_{S1} + E_{S2,\\text{LB}} + E_{S3}, \\qquad E_{\\text{gesamt, MB}} = E_{S1} + E_{S2,\\text{MB}} + E_{S3}$$"]
    write_note("00_Start.md", dict(typ="moc", tags=["typ/moc"]), "\n".join(body))


def gen_vorlagen() -> None:
    hint = "Zuerst im maßgeblichen Register oder Decision Log erfassen (G5), dann hier verknüpfen.\n"
    write_raw("99_Vorlagen/Vorlage Entscheidung.md",
              '---\nid: "D-"\ntyp: "entscheidung"\ntitel: ""\nstatus: "Vorschlag"\nap: ""\ntags:\n  - "typ/entscheidung"\n  - "status/vorschlag"\n---\n'
              f"# D- \n\n> [!note] {hint}\n| Feld | Inhalt |\n|---|---|\n| Typ | Entscheidung, Annahme, Ausschluss, KI, Korrektur |\n"
              "| Datum | {{date}} |\n| Gegenstand | |\n| Begründung | |\n| Betroffene IDs | |\n| Ergebniswirkung | |\n"
              "| Verantwortlich | |\n| Prüfer | |\n", overwrite=False)
    write_raw("99_Vorlagen/Vorlage Annahme.md",
              '---\nid: "AN-"\ntyp: "annahme"\ntitel: ""\nstatus: "Vorschlag"\ntags:\n  - "typ/annahme"\n---\n'
              f"# AN- \n\n> [!note] {hint}\n| Feld | Inhalt |\n|---|---|\n| Methode | Hochrechnung, Proxy, spend-based |\n"
              "| Datum | {{date}} |\n| Lücke | |\n| Annahme | |\n| Datenbasis | |\n| Unsicherheit | |\n| Betroffene IDs | |\n"
              "| Ergebniswirkung | |\n", overwrite=False)
    write_raw("99_Vorlagen/Vorlage Klärungspunkt.md",
              '---\nid: "K-"\ntyp: "klaerungspunkt"\ntitel: ""\nstatus: "offen"\ntags:\n  - "typ/klaerungspunkt"\n  - "status/offen"\n---\n'
              f"# K- \n\n> [!note] {hint}\n| Feld | Inhalt |\n|---|---|\n| Punkt | |\n| Belege | |\n| Vorschlag | |\n"
              "| Rolle | |\n| Ersatzannahme | |\n| Status | offen |\n", overwrite=False)


def gen_obsidian_config() -> None:
    cfg = ROOT / ".obsidian"
    cfg.mkdir(exist_ok=True)
    defaults = {
        "app.json": {"newFileLocation": "folder", "newFileFolderPath": VAULT_DIR,
                     "attachmentFolderPath": f"{VAULT_DIR}/_Anhaenge", "showUnsupportedFiles": True,
                     "useMarkdownLinks": False, "userIgnoreFilters": ["Arbeit/99_Archiv/"]},
        "templates.json": {"folder": f"{VAULT_DIR}/99_Vorlagen", "dateFormat": "DD.MM.YYYY"},
    }
    for name, data in defaults.items():
        p = cfg / name
        if not p.exists():
            p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    VAULT.mkdir(exist_ok=True)
    KNOWN.update({"Belegindex", "Index Einheiten", "Index Faktoren", "Faktorquellen", "Index Annahmen",
                  "Vier-Augen-Matrix", "00_Abgabecheckliste", "Index Prüfbefunde",
                  "Scope-3-Relevanz", "KI-Nutzung", "Rückverfolgungstest"})
    gen_obsidian_config()
    gen_regeln()
    gen_aps()
    gen_register_obj("D", DEC)
    gen_register_obj("AN", ANN)
    gen_register_obj("K", KP)
    gen_index_obj()
    gen_einheiten()
    gen_faktoren()
    gen_rollen()
    gen_belege()
    gen_pruefung()
    gen_log_extras()
    gen_dokumente()
    gen_vorlagen()
    gen_start()
    print(f"Vault: {ROOT}")
    for k, v in SRC.items():
        print(f"  Quelle {k}: {rel(v) if v else 'fehlt'}")
    print(f"  Notizen geschrieben: {len(WRITTEN)}")
    print(f"  Prüfbefunde {len(P_BEF)}, Belege {len(BELEG)}, PDFs {len(PDFS)}, D {len(DEC)}, AN {len(ANN)}, K {len(KP)}, F {len(FAKTOREN)}, Q {len(QUELL)}")


if __name__ == "__main__":
    main()
