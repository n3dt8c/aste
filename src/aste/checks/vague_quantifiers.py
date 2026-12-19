"""K9 - Vage Mengenangaben durch Zahlen ersetzen."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "K9"
NAME = "Vage Mengen"


def check(text: str) -> list[Finding]:
    rules = load_rules()
    pattern = re.compile(
        r"\b(?:" + "|".join(re.escape(word) for word in rules.vague_quantifiers) + r")\b",
        re.IGNORECASE,
    )
    clean = strip_code(text)
    findings = []
    for match in pattern.finditer(clean):
        before = clean[max(0, match.start() - 6) : match.start()].lower()
        if any(before.rstrip().endswith(prefix) for prefix in rules.vague_skip_before):
            continue
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(
                RULE_ID, rules.messages["vague"].format(word=match.group(0)), line, column, "hinweis"
            )
        )
    return findings
