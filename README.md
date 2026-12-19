# aste

ASTE-100 in der Praxis: ein Werkzeug für klare deutsche Texte von KI-Agenten.

ASTE-100 ist ein kontrollierter Schreibstandard.
Er leitet sich aus ASD-STE100 ab, dem Simplified Technical English der Luftfahrt.
Kurze Sätze, ein Name pro Sache und aktive Verben machen Text eindeutig.

## Features

- Zehn Kern-Regeln als Modus für Agenten.
- Neun mechanische Checks: Satzlänge, Semikolon, Kontraktionen, Nominalstil, Passiv, Hilfsverb-Ketten, Füllwörter, vage Mengen, Glossar-Synonyme.
- Ohne Eingabe schreibt `aste check` eine frische `aste-demo.md`.
- JSON-Ausgabe für Agenten: `aste check datei.md --json`.

## Installation

```bash
uv sync
uv run aste --version
```

## Quickstart

```bash
uv run aste check README.md      # Diese Datei prüfen
uv run aste check                # Demo schreiben und prüfen
uv run aste mode --install       # Modus in AGENTS.md schreiben
```

## Befehle

| Befehl | Was er macht |
|---|---|
| `aste check [datei\|-]` | Text prüfen. Exit 0 = sauber, 1 = Befunde, 2 = Fehler. |
| `aste score [datei]` | Anteil bestandener Checks. |
| `aste rules` | Alle Checks auflisten. |
| `aste glossary [wort]` | Glossar anzeigen oder nachschlagen. |
| `aste mode [--install\|--skill]` | Kern-Regeln ausgeben oder installieren. |

## Der Standard

Der Kern hat zehn Regeln.
Die volle Version hat 53 übernommene Regeln aus ASD-STE100 und zehn KI-Regeln.
Sie steht in [skills/aste/references/ASTE-100.md](skills/aste/references/ASTE-100.md).
Der Skill liegt in [skills/aste/SKILL.md](skills/aste/SKILL.md).

Die Regel-Daten liegen in `rules/`: `core.md`, `checks.json` und `glossary.json`.
Ändern ohne Python.

## Entwickeln

```bash
uv run pytest       # Tests
uv run aste check   # Selbsttest
```

## Status

v0.1.0 alpha. Ein persönliches Projekt von n3dt8c.
