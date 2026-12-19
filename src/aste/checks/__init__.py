"""Registry aller Prüfungen."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from aste.checks import semicolon
from aste.lib.findings import Finding


@dataclass(frozen=True)
class Check:
    """Eine registrierte Prüfung."""

    rule_id: str
    name: str
    fn: Callable[[str], list[Finding]]


CHECKS: list[Check] = [
    Check(semicolon.RULE_ID, semicolon.NAME, semicolon.check),
]


def run_checks(text: str) -> list[Finding]:
    findings = [finding for registered in CHECKS for finding in registered.fn(text)]
    return sorted(findings, key=lambda f: (f.line, f.column, f.rule_id))
