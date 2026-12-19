"""Text-Basis: Code entfernen, deutsche Sätze teilen, Wörter zählen."""

from __future__ import annotations

import re
from dataclasses import dataclass

_FENCED = re.compile(r"```.*?(?:```|\Z)", re.S)
_INLINE = re.compile(r"`[^`\n]*`")
_BADGE = re.compile(r"\[!\[[^\]]*\]\([^)\s]*\)\]\([^)\s]*\)")
_LINK_TARGET = re.compile(r"\]\([^)]*\)")
_HTML_TAG = re.compile(r"<[^>\n]+>")
_HEADING = re.compile(r"(?m)^#{1,6}\s+")
_BULLET = re.compile(r"(?m)^\s*[-*+]\s+")

_ABBREVIATIONS = (
    "z. B.",
    "z.B.",
    "d. h.",
    "d.h.",
    "u. a.",
    "u.a.",
    "usw.",
    "ca.",
    "Nr.",
    "Abs.",
    "Art.",
    "vgl.",
    "bzw.",
    "inkl.",
    "Dr.",
    "Prof.",
    "min.",
    "max.",
    "ff.",
)


@dataclass(frozen=True)
class Sentence:
    """Ein Satz mit Position im Originaltext."""

    text: str
    offset: int
    line: int


def strip_code(text: str) -> str:
    """Ersetzt fenced und inline Code durch Leerzeichen. Zeilen bleiben erhalten."""

    def blank(match: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    return _INLINE.sub(blank, _FENCED.sub(blank, text))


def strip_markup(text: str) -> str:
    """Entfernt Markdown-Struktur, die kein Prosatext ist. Länge bleibt erhalten."""

    def blank(match: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    text = _BADGE.sub(blank, text)
    text = _LINK_TARGET.sub(blank, text)
    text = _HTML_TAG.sub(blank, text)
    text = _HEADING.sub(lambda m: ". ".ljust(len(m.group(0))), text)
    text = _BULLET.sub(blank, text)
    return text


def split_sentences(text: str) -> list[Sentence]:
    """Teilt Text an Satzzeichen. Abkürzungen wie "z. B." teilen nicht."""

    protected = text
    for abbreviation in _ABBREVIATIONS:
        protected = re.sub(
            re.escape(abbreviation),
            abbreviation.replace(".", "\x00"),
            protected,
            flags=re.IGNORECASE,
        )

    sentences: list[Sentence] = []
    start = 0
    for match in re.finditer(r"[.!?]+(?=\s|$)", protected):
        end = match.end()
        while start < end and protected[start].isspace():
            start += 1
        chunk = text[start:end].strip()
        if chunk:
            sentences.append(Sentence(chunk, start, text.count("\n", 0, start) + 1))
        start = end

    while start < len(protected) and protected[start].isspace():
        start += 1
    if start < len(protected):
        chunk = text[start:].strip()
        if chunk:
            sentences.append(Sentence(chunk, start, text.count("\n", 0, start) + 1))
    return sentences


def count_words(sentence: str) -> int:
    return len(re.findall(r"\S+", sentence))


def line_col(text: str, offset: int) -> tuple[int, int]:
    """1-basierte Zeile und Spalte für einen Offset."""

    line = text.count("\n", 0, offset) + 1
    column = offset - text.rfind("\n", 0, offset)
    return line, column
