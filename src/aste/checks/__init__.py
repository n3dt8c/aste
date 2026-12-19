"""Registry aller Prüfungen."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from aste.checks import contractions, semicolon, sentence_length
from aste.lib.findings import Finding


@dataclass(frozen=True)
class Check:
    """Eine registrierte Prüfung."""

    rule_id: str
    name: str
    fn: Callable[[str], list[Finding]]


CHECKS: list[Check] = [
    Check(semicolon.RULE_ID, semicolon.NAME, semicolon.check),
    Check(sentence_length.RULE_ID, sentence_length.NAME, sentence_length.check),
    Check(contractions.RULE_ID, contractions.NAME, contractions.check),
]


def run_checks(text: str) -> list[Finding]:
    findings = [finding for registered in CHECKS for finding in registered.fn(text)]
    return sorted(findings, key=lambda f: (f.line, f.column, f.rule_id))
