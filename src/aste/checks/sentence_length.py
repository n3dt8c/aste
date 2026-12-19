"""A5.1 - Sätze kurz halten."""

from __future__ import annotations

from aste.lib.findings import Finding
from aste.lib.text import count_words, line_col, split_sentences, strip_code, strip_markup
from aste.rules import load_rules

RULE_ID = "A5.1"
NAME = "Satzlänge"


def check(text: str) -> list[Finding]:
    max_words = load_rules().max_words
    clean = strip_markup(strip_code(text))
    findings = []
    for sentence in split_sentences(clean):
        words = count_words(sentence.text)
        if words > max_words:
            column = line_col(clean, sentence.offset)[1]
            findings.append(
                Finding(
                    RULE_ID,
                    f"Satz zu lang: {words} Wörter (max. {max_words}).",
                    sentence.line,
                    column,
                    "hinweis",
                )
            )
    return findings
