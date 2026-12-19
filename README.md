<div align="center">

# aste

**ASTE-100 - ein kontrollierter deutscher Schreibstandard für KI-Agenten**

[![Status: alpha](https://img.shields.io/badge/status-v0.1.0%20alpha-orange)](#status)
[![Sprache: Python](https://img.shields.io/badge/sprache-python-3776AB)](#voraussetzungen)
[![Python: >=3.11](https://img.shields.io/badge/python-%3E%3D3.11-green)](#voraussetzungen)
[![Lizenz: AGPL-3.0](https://img.shields.io/badge/lizenz-AGPL--3.0-blue)](LICENSE)
[![Standard: ASTE-100](https://img.shields.io/badge/standard-ASTE--100-purple)](skills/aste/references/ASTE-100.md)

Abgeleitet aus ASD-STE100, dem Simplified Technical English der Luftfahrt.
Ein Regelwerk, ein Prüfer und ein Skill für jeden KI-Agenten.

</div>

---

## 📖 Inhaltsverzeichnis

- [Was ist ASTE-100?](#-was-ist-aste-100)
- [Warum?](#-warum)
- [Features](#-features)
- [Voraussetzungen](#-voraussetzungen)
- [Quickstart](#-quickstart)
- [Befehle](#️-befehle)
- [Der Standard](#-der-standard)
- [Regeln anpassen](#️-regeln-anpassen)
- [Skill](#-skill)
- [Entwickeln](#️-entwickeln)
- [Status](#-status)
- [Lizenz](#️-lizenz)

## 🧠 Was ist ASTE-100?

ASTE-100 ist ein kontrollierter Schreibstandard für die Ausgaben von KI-Agenten.
Er leitet sich aus ASD-STE100 ab.
STE entstand für Wartungshandbücher der Luftfahrt.
Kurze Sätze und ein fester Sinn pro Wort machen Text eindeutig.

ASTE-100 übernimmt diese Idee.
Er ist für Deutsch angepasst und gilt für alle Domänen.
Nicht nur für Luftfahrt.

Der Standard hat zwei Ebenen:

- **Kern:** Zehn Regeln, die immer gelten.
- **Volle Version:** 53 STE-Regeln, davon 52 übernommene, und zehn KI-Regeln.

## ❓ Warum?

Zwei Dinge fielen bei der Arbeit auf.

**Deutsch ist schwer**. Komposita sind ein Grund: „Flugzeugwartungshandbuch" ist ein Wort mit vier Teilen. Leser müssen es erst in seine Teile zerlegen. Dazu kommen Fälle, Nominalstil und lange verschachtelte Sätze.

**Englisch ist verbreiteter, aber nicht eindeutiger**. Englisch hat eigene Fallen: Synonyme, -ing-Formen, Partikelverben. Ein Beispiel: „clear" hat mehr als einen Sinn. „give off" ist ein Partikelverb. Deshalb entstand STE überhaupt: erst für Wartungshandbücher der Luftfahrt, für Leser, die kein Muttersprachler waren. Ein missverstandener Satz kostet Geld oder gefährdet Menschen.

Die Antwort ist überall gleich: kurze Sätze, ein Sinn pro Wort, ein Name pro Sache, aktiv statt Passiv.

ASTE-100 übernimmt diese Idee und macht sie sprachneutral:

- Ein Profil für Deutsch.
- Ein Profil für Englisch.
- Jede weitere Sprache als eigener Ordner.

Agenten schreiben viel Text.
Unklarer Text kostet Zeit und führt zu Fehlern.
Ein fester Standard löst das.

## ✨ Features

- **Modus:** Zehn Kern-Regeln als Prompt-Block oder in AGENTS.md.
- **Prüfer:** Neun mechanische Checks für deutschen Text.
- **Demo:** Ohne Eingabe schreibt `aste check` eine frische `aste-demo.md`.
- **JSON:** Maschinenlesbare Befunde für Agenten.
- **Daten statt Code:** Alle Regeln liegen in `rules/`.

## 📋 Voraussetzungen

- Python >= 3.11
- uv

## 🚀 Quickstart

```bash
uv sync
uv run aste --version
uv run aste check README.md
uv run aste mode --install
```

## ⌨️ Befehle

| Befehl | Was er macht |
|---|---|
| `aste check [datei\|-]` | Text prüfen. Exit 0 = sauber, 1 = Befunde, 2 = Fehler. |
| `aste score [datei]` | Anteil bestandener Checks. |
| `aste rules` | Alle Checks auflisten. |
| `aste glossary [wort]` | Glossar anzeigen oder nachschlagen. |
| `aste mode [--install\|--skill]` | Kern-Regeln ausgeben oder installieren. |

## 📖 Der Standard

Der Kern hat zehn Regeln.
Die volle Version hat 53 STE-Regeln, davon 52 übernommene, und zehn KI-Regeln.
Die Details stehen in [skills/aste/references/ASTE-100.md](skills/aste/references/ASTE-100.md).

## 🌍 Sprachen

Das Werkzeug bringt zwei Profile mit: `en` (Englisch) und `de` (Deutsch).
Englisch ist die Weltsprache.
Die meisten KI-Modelle arbeiten auf Englisch am besten.
Default ist `en`.
Für deutschen Text gilt `ASTE_LANG=de` oder `--lang de`:

```bash
ASTE_LANG=de uv run aste check README.md
uv run aste --lang de check README.md
```

Ein eigenes Profil ist ein Ordner unter `rules/`:

```
rules/xx/
├── core.md
├── checks.json
├── glossary.json
├── messages.json
└── demo.md
```

Dann `ASTE_LANG=xx`.

## ⚙️ Regeln anpassen

Die Regel-Daten liegen in `rules/`:

- `rules/core.md` enthält die zehn Kern-Regeln.
- `rules/checks.json` enthält Füllwörter, vage Mengen, Synonyme und das Wortlimit.
- `rules/glossary.json` enthält erlaubte Wörter mit ihrem Sinn.

Ein anderer Ordner ist über `ASTE_RULES_DIR` möglich.
Kein Python nötig.

## 🤖 Skill

Der Skill liegt in `skills/aste/SKILL.md`.
Installieren mit:

```bash
uv run aste mode --skill
```

## 🛠️ Entwickeln

```bash
uv run pytest
ASTE_LANG=de uv run aste check README.md   # Selbsttest
```

## 📌 Status

v0.1.0 alpha.
Ein persönliches Projekt von n3dt8c.
Der Prüfer arbeitet heuristisch.
Ein Mensch oder ein LLM prüft die semantischen Regeln.

## ⚖️ Lizenz

AGPL-3.0. Siehe [LICENSE](LICENSE).
