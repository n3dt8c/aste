"""A5.1 - Sätze kurz halten."""

from __future__ import annotations

from aste.lib.findings import Finding
from aste.lib.text import count_words, line_col, split_sentences, strip_code

RULE_ID = "A5.1"
NAME = "Satzlänge"
MAX_WORDS = 20


def check(text: str) -> list[Finding]:
    clean = strip_code(text)
    findings = []
    for sentence in split_sentences(clean):
        words = count_words(sentence.text)
        if words > MAX_WORDS:
            column = line_col(clean, sentence.offset)[1]
            findings.append(
                Finding(
                    RULE_ID,
                    f"Satz zu lang: {words} Wörter (max. {MAX_WORDS}).",
                    sentence.line,
                    column,
                    "hinweis",
                )
            )
    return findings
