"""Regel-Daten aus rules/<lang>/ laden. Der Code enthält nur Mechanismen."""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from pathlib import Path

_CORE_LINE = re.compile(r"^\d+\.\s+(.+)$")
DEFAULT_LANGUAGE = "en"


@dataclass(frozen=True)
class Rules:
    """Alle Daten eines Sprachprofils aus rules/<lang>/."""

    language: str
    core_rules: list[str]
    max_words: int
    abbreviations: list[str]
    passive_auxiliaries: list[str]
    passive_participle: str
    nominal_suffixes: list[str]
    nominal_whitelist: set[str]
    contraction_pattern: str
    aux1: str
    aux2: str
    vague_skip_before: list[str]
    fillers: list[str]
    vague_quantifiers: list[str]
    synonyms: list[tuple[str, str]]
    glossary: dict[str, str]
    messages: dict[str, str]
    demo: str


def language() -> str:
    return os.environ.get("ASTE_LANG", DEFAULT_LANGUAGE)


def find_rules_dir() -> Path:
    """Suchreihenfolge: ASTE_RULES_DIR, ./rules, Projektwurzel neben src/."""
    env = os.environ.get("ASTE_RULES_DIR")
    if env:
        return Path(env)
    cwd = Path.cwd() / "rules"
    if cwd.is_dir():
        return cwd
    return Path(__file__).resolve().parents[2] / "rules"


def _load_core(path: Path) -> list[str]:
    rules = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = _CORE_LINE.match(line.strip())
        if match:
            rules.append(match.group(1).strip())
    return rules


def load_rules() -> Rules:
    lang = language()
    base = find_rules_dir() / lang
    checks = json.loads((base / "checks.json").read_text(encoding="utf-8"))
    glossary = json.loads((base / "glossary.json").read_text(encoding="utf-8"))
    messages = json.loads((base / "messages.json").read_text(encoding="utf-8"))
    return Rules(
        language=lang,
        core_rules=_load_core(base / "core.md"),
        max_words=int(checks["max_words"]),
        abbreviations=list(checks["abbreviations"]),
        passive_auxiliaries=list(checks["passive_auxiliaries"]),
        passive_participle=str(checks["passive_participle"]),
        nominal_suffixes=list(checks["nominal_suffixes"]),
        nominal_whitelist={word.casefold() for word in checks["nominal_whitelist"]},
        contraction_pattern=str(checks["contraction_pattern"]),
        aux1=str(checks["aux1"]),
        aux2=str(checks["aux2"]),
        vague_skip_before=list(checks.get("vague_skip_before", [])),
        fillers=list(checks["fillers"]),
        vague_quantifiers=list(checks["vague_quantifiers"]),
        synonyms=[(entry["pattern"], entry["approved"]) for entry in checks["synonyms"]],
        glossary={str(word): str(meaning) for word, meaning in glossary.items()},
        messages={str(key): str(value) for key, value in messages.items()},
        demo=(base / "demo.md").read_text(encoding="utf-8"),
    )
