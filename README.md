<div align="center">

# aste

**ASTE-100 - a controlled German and English writing standard for AI agents**.

[![Status: alpha](https://img.shields.io/badge/status-v0.2.0%20alpha-orange)](#status)
[![Language: Python](https://img.shields.io/badge/language-python-3776AB)](#requirements)
[![Python: >=3.11](https://img.shields.io/badge/python-%3E%3D3.11-green)](#requirements)
[![License: AGPL-3.0](https://img.shields.io/badge/license-AGPL--3.0-blue)](LICENSE)
[![Standard: ASTE-100](https://img.shields.io/badge/standard-ASTE--100-purple)](skills/aste/references/ASTE-100.md)

Derived from ASD-STE100, the Simplified Technical English of aerospace.
One rule set, one checker, one skill for any AI agent.

</div>

---

## 📖 Table of Contents

- [What is ASTE-100?](#-what-is-aste-100)
- [Why?](#-why)
- [Features](#-features)
- [Requirements](#-requirements)
- [Quickstart](#-quickstart)
- [Commands](#️-commands)
- [The standard](#-the-standard)
- [Languages](#-languages)
- [Custom rules](#️-custom-rules)
- [Skill](#-skill)
- [Development](#️-development)
- [Status](#-status)
- [License](#️-license)

## 🧠 What is ASTE-100?

ASTE-100 is a controlled writing standard for AI agent output.
It derives from ASD-STE100.
STE served aircraft maintenance manuals.
Short sentences and one fixed meaning per word make text unambiguous.

ASTE-100 takes that idea.
It has a German profile and an English profile.
It applies to all domains, not only aerospace.

The standard has two levels:

- **Core:** ten rules that always apply.
- **Full version:** 53 STE rules, 52 adopted, plus ten AI rules.

## ❓ Why?

Two things stood out while working on this.

**German is hard**. Compounds are one reason: „Flugzeugwartungshandbuch" is one word with four parts. Readers must split it first. Add cases, nominal style and long nested sentences.

**English is more widespread, but not more precise**. English has its own traps: synonyms, -ing forms, phrasal verbs. That is why STE exists at all: first for aircraft maintenance manuals, for readers who were not native speakers. A misread sentence costs money or endangers people.

The answer is the same everywhere: short sentences, one meaning per word, one name per thing, active instead of passive.

ASTE-100 takes this idea and makes it language-neutral:

- A profile for German.
- A profile for English.
- Any other language as its own folder.

Agents write a lot of text.
Unclear text costs time and causes errors.
A fixed standard solves that.

## ✨ Features

- **Mode:** ten core rules as a prompt block or in AGENTS.md.
- **Checker:** nine mechanical checks for German and English text.
- **Demo:** with no input, `aste check` writes a fresh `aste-demo.md`.
- **JSON:** machine-readable findings for agents.
- **Data instead of code:** all rules live in `rules/`.

## 📋 Requirements

- Python >= 3.11
- uv

## 🚀 Quickstart

```bash
uv sync
uv run aste --version
uv run aste check README.md
uv run aste mode --install
```

## ⌨️ Commands

| Command | What it does |
|---|---|
| `aste check [file\|-]` | Check text. Exit 0 = clean, 1 = findings, 2 = error. |
| `aste score [file]` | Share of passed checks. |
| `aste rules` | List all checks. |
| `aste glossary [word]` | Show the glossary or look up a word. |
| `aste mode [--install\|--skill]` | Print or install the core rules. |

## 📖 The standard

The core has ten rules.
The full version has 53 STE rules, 52 adopted, plus ten AI rules.
Details: [skills/aste/references/ASTE-100.md](skills/aste/references/ASTE-100.md).

## 🌍 Languages

The tool ships two profiles: `en` (English) and `de` (German).
English is the world language.
Most AI models perform best in English.
Default is `en`.
For German text use `ASTE_LANG=de` or `--lang de`:

```bash
ASTE_LANG=de uv run aste check datei.md
uv run aste --lang de check datei.md
```

A custom profile is a folder under `rules/`:

```
rules/xx/
├── core.md
├── checks.json
├── glossary.json
├── messages.json
└── demo.md
```

Then run `ASTE_LANG=xx`.

German output example (de profile):

```text
README.md:3:12  [A8.1]  Semikolon vermeiden. Zwei Sätze schreiben.
1 Befund.
```

## ⚙️ Custom rules

The rule data lives in `rules/<lang>/`:

- `core.md` holds the ten core rules.
- `checks.json` holds word lists, limits and language mechanics.
- `glossary.json` holds approved words with their meaning.
- `messages.json` holds output texts.
- `demo.md` is the demo text.

Another folder works through `ASTE_RULES_DIR`.
No Python needed.

## 🤖 Skill

The skill lives in `skills/aste/SKILL.md`.
Install with:

```bash
uv run aste mode --skill
```

## 🛠️ Development

```bash
uv run pytest
uv run aste check README.md   # self-test
```

## 📌 Status

v0.2.0 alpha.
A personal project by n3dt8c.
The checker is heuristic.
A human or an LLM checks the semantic rules.

## ⚖️ License

AGPL-3.0. See [LICENSE](LICENSE).
