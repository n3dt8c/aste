"""A1.13 - Kein Nominalstil."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "A1.13"
NAME = "Nominalstil"


def check(text: str) -> list[Finding]:
    rules = load_rules()
    suffixes = "|".join(re.escape(suffix) for suffix in rules.nominal_suffixes)
    pattern = re.compile(rf"\b[A-Za-zÄÖÜäöüß][A-Za-zäöüß]*(?:{suffixes})\b", re.IGNORECASE)
    clean = strip_code(text)
    findings = []
    for match in pattern.finditer(clean):
        word = match.group(0)
        if word.casefold() in rules.nominal_whitelist:
            continue
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(RULE_ID, rules.messages["nominal"].format(word=word), line, column, "hinweis")
        )
    return findings
