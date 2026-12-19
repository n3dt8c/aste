# Changelog

## 0.2.0 - 2026-12-20

- Language profiles: `rules/de/` and `rules/en/`. Default is `en`.
- `--lang` and `ASTE_LANG` select the profile.
- Language mechanics live in `checks.json`: abbreviations, passive, nominal style, contractions, auxiliaries.
- Messages, check names and the demo text live per profile.
- All rules are data. The code holds mechanisms only.
- README and CHANGELOG in English. German examples stay in code blocks.

## 0.1.0 - 2026-12-19

- First scaffold: CLI with `check`, `score`, `rules`, `glossary`, `mode`.
- Nine mechanical checks per ASTE-100.
- Skill and core rule set (10 rules).
- Rule data in `rules/` instead of hardcoded Python.
- Fix: `mode --install` refuses incomplete markers and loses no content.
- Fix: non-UTF-8 files report an error and exit 2 instead of a traceback.
- README reworked in skyplug style.
- The sentence length check ignores Markdown structure.
- License: AGPL-3.0.
