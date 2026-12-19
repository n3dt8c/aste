"""Regel-Daten aus rules/ laden. Der Code enthält nur Mechanismen."""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from pathlib import Path

_CORE_LINE = re.compile(r"^\d+\.\s+(.+)$")


@dataclass(frozen=True)
class Rules:
    """Alle Daten, die aus rules/ kommen."""

    core_rules: list[str]
    max_words: int
    fillers: list[str]
    vague_quantifiers: list[str]
    synonyms: list[tuple[str, str]]
    glossary: dict[str, str]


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
    base = find_rules_dir()
    checks = json.loads((base / "checks.json").read_text(encoding="utf-8"))
    glossary = json.loads((base / "glossary.json").read_text(encoding="utf-8"))
    return Rules(
        core_rules=_load_core(base / "core.md"),
        max_words=int(checks["max_words"]),
        fillers=list(checks["fillers"]),
        vague_quantifiers=list(checks["vague_quantifiers"]),
        synonyms=[(entry["pattern"], entry["approved"]) for entry in checks["synonyms"]],
        glossary={str(word): str(meaning) for word, meaning in glossary.items()},
    )
