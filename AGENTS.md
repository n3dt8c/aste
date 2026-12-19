# AGENTS.md - aste

Guidance for AI agents working on this repository. Read this file first, then the README.

## Was dieses Projekt ist

`aste` ist ein Python-CLI und ein Agent-Skill für ASTE-100, einen kontrollierten deutschen Schreibstandard (abgeleitet aus ASD-STE100). Die CLI prüft Text mechanisch, gibt den Kern-Regelsatz aus und installiert ihn in AGENTS.md oder als Skill.

## Setup

```bash
uv sync
uv run pytest
uv run aste --version
```

## Architektur-Karte

- `src/aste/cli.py` - argparse, Subcommands (`check`, `score`, `rules`, `glossary`, `mode`)
- `src/aste/checks/` - eine Datei pro Prüfung, Registry in `__init__.py`
- `src/aste/lib/text.py` - Code entfernen, Sätze teilen, Wörter zählen, Positionen
- `src/aste/lib/findings.py` - Befundmodell, Text- und JSON-Ausgabe
- `src/aste/mode.py` - Kern-Block rendern und marker-basiert installieren
- `src/aste/rules.py` - Loader für `rules/` (Glossar, Füllwörter, Synonyme, Limits, Kern-Regeln)
- `src/aste/texts.py` - feste Texte (Skill-Prefix)
- `rules/<lang>/` - Sprachprofile (`de`, `en`): `core.md`, `checks.json`, `glossary.json`, `messages.json`, `demo.md`
- `tests/` - pytest, eine Datei pro Modul
- `skills/aste/` - `SKILL.md` und `references/ASTE-100.md`
- `docs/superpowers/` - Design und Plan

## Invarianten - nicht brechen

1. Laufzeit ohne Abhängigkeiten: nur die Standardbibliothek.
2. Code in Markdown (fenced und inline) wird nie geprüft.
3. Exit-Codes: 0 = sauber, 1 = Befunde, 2 = Fehler.
4. `mode --install` ist idempotent. Marker werden nie von Hand editiert.
5. Checks sind Heuristiken, keine Fakten. Severity `hinweis` für Vermutungen.
6. Deutsch ist die Ausgabesprache.
7. Sprache kommt aus `rules/<lang>/`. Default ist `en`. `ASTE_LANG` übersteuert.

## Konventionen

- TDD: erst der rote Test, dann die Implementierung.
- Modulnamen in snake_case, Testdateien `test_<modul>.py`.
- UTF-8, Umlaute sind Pflichtfälle.
- Commit-Stil: konventionelle Commits (`feat(...)`, `fix(...)`, `docs: ...`).

<!-- ASTE:BEGIN -->
## ASTE-Modus (ASTE-100 Kern)

Schreibe nach diesen 10 Regeln:

1. Ein Wort, eine Bedeutung.
2. Ein Name für eine Sache.
3. Maximal 20 Wörter pro Satz.
4. Eine Anweisung pro Satz.
5. Aktiv schreiben, Anweisungen im Imperativ.
6. Kein Nominalstil: Verb statt Substantiv.
7. Nichts auslassen, was zum Verstehen nötig ist.
8. Ein Thema pro Absatz.
9. Keine Floskeln und Füllwörter.
10. Unsicherheit sagen, nicht erfinden.

Vollständige Spezifikation: ASTE-100. Prüfen mit `aste check`.
<!-- ASTE:END -->
