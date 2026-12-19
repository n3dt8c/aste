"""Registry aller Prüfungen."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from aste.checks import (
    aux_chains,
    contractions,
    filler_words,
    glossary_synonyms,
    nominal_style,
    passive,
    semicolon,
    sentence_length,
    vague_quantifiers,
)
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
    Check(nominal_style.RULE_ID, nominal_style.NAME, nominal_style.check),
    Check(passive.RULE_ID, passive.NAME, passive.check),
    Check(aux_chains.RULE_ID, aux_chains.NAME, aux_chains.check),
    Check(filler_words.RULE_ID, filler_words.NAME, filler_words.check),
    Check(vague_quantifiers.RULE_ID, vague_quantifiers.NAME, vague_quantifiers.check),
    Check(glossary_synonyms.RULE_ID, glossary_synonyms.NAME, glossary_synonyms.check),
]


def run_checks(text: str) -> list[Finding]:
    findings = [finding for registered in CHECKS for finding in registered.fn(text)]
    return sorted(findings, key=lambda f: (f.line, f.column, f.rule_id))
