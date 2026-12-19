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
