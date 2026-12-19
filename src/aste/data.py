"""Feste Daten für die Prüfungen."""

FILLERS: list[str] = [
    "eigentlich",
    "halt",
    "quasi",
    "sozusagen",
    "irgendwie",
    "gewissermaßen",
    "wohl",
    "eben",
    "nun mal",
    "natürlich",
    "selbstverständlich",
    "gerne",
    "gern",
    "großartig",
    "toll",
    "super",
    "spannend",
    "interessant",
]

VAGUE_QUANTIFIERS: list[str] = [
    "einige",
    "einiger",
    "einigen",
    "manche",
    "mancher",
    "viele",
    "vieler",
    "vielen",
    "wenige",
    "mehrere",
    "zahlreiche",
    "diverse",
    "etliche",
]

SYNONYM_PATTERNS: list[tuple[str, str]] = [
    (r"\bcheck(?:e|st|t|en|te|test|ten)\b", "prüfen"),
    (r"\berzeug(?:e|st|t|en|te|test|ten)\b", "erstellen"),
    (r"\banleg(?:e|st|t|en|te|test|ten)\b", "erstellen"),
    (r"\bmodifizier(?:e|st|t|en|te|test|ten)\b", "ändern"),
]

DEMO_TEXT = """# ASTE-Demo

Diese Datei wurde erzeugt; sie zeigt Befunde.

Das ist eigentlich ein sehr langer Satz, der absichtlich viele Wörter enthält, damit die Prüfung auf Satzlänge etwas findet, denn genau das soll die Demo zeigen.

Die Durchführung der Prüfung erfolgt automatisch.
"""

GLOSSARY: dict[str, str] = {
    "ausführen": "Einen Befehl oder ein Programm starten.",
    "erstellen": "Eine neue Datei oder ein neues Objekt anlegen.",
    "ändern": "Den Inhalt einer Datei anpassen.",
    "löschen": "Eine Datei oder Daten dauerhaft entfernen.",
    "prüfen": "Feststellen, ob etwas korrekt ist, durch Lesen oder Nachrechnen.",
    "testen": "Code ausführen, um Fehler zu finden.",
}

CORE_RULES: list[tuple[str, str]] = [
    ("M1", "Ein Wort, eine Bedeutung."),
    ("M2", "Ein Name für eine Sache."),
    ("M3", "Maximal 20 Wörter pro Satz."),
    ("M4", "Eine Anweisung pro Satz."),
    ("M5", "Aktiv schreiben, Anweisungen im Imperativ."),
    ("M6", "Kein Nominalstil: Verb statt Substantiv."),
    ("M7", "Nichts auslassen, was zum Verstehen nötig ist."),
    ("M8", "Ein Thema pro Absatz."),
    ("M9", "Keine Floskeln und Füllwörter."),
    ("M10", "Unsicherheit sagen, nicht erfinden."),
]

SKILL_PREFIX = """---
name: aste
description: Schreibt und prüft deutschen Text nach ASTE-100, dem kontrollierten Schreibstandard für KI-Agenten (abgeleitet aus ASD-STE100). Nutzen, wenn Text für Menschen klar, eindeutig und knapp sein soll, für Dokumentation, Agenten-Antworten oder wenn ein Text gegen die ASTE-Regeln geprüft werden soll.
---

# ASTE-100

"""
