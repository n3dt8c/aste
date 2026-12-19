# Changelog

## 0.2.0 - 2026-12-20

- Sprachprofile: `rules/de/` und `rules/en/`. Default ist `en`.
- `--lang` und `ASTE_LANG` wählen das Profil.
- Sprachspezifische Mechanik liegt in `checks.json`: Abkürzungen, Passiv, Nominalstil, Kontraktionen, Hilfsverben.
- Meldungen liegen in `messages.json` pro Profil.
- Demo-Text liegt in `demo.md` pro Profil.
- Alle Regeln sind reine Daten. Der Code enthält nur Mechanismen.

## 0.1.0 - 2026-12-19

- Erstes Gerüst: CLI mit `check`, `score`, `rules`, `glossary`, `mode`.
- Neun mechanische Checks nach ASTE-100.
- Skill und Kern-Regelsatz (10 Regeln).
- Regel-Daten liegen in `rules/` (`core.md`, `checks.json`, `glossary.json`). Der Code enthält nur Mechanismen.
- Fix: `mode --install` verweigert unvollständige Marker und verliert keine Inhalte.
- Fix: Nicht-UTF-8-Dateien melden einen Fehler und Exit 2 statt Traceback.
- README überarbeitet: Badges, Inhaltsverzeichnis, Abschnitte wie bei skyplug.
- Der Satzlängen-Check ignoriert Markdown-Struktur (Badges, Link-Ziele, HTML, Überschriften).
- Lizenz: AGPL-3.0.
