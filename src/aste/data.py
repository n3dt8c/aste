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
