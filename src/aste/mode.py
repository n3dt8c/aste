"""ASTE-Modus: Kern-Regeln rendern und in Dateien installieren."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from aste.rules import load_rules

BEGIN = "<!-- ASTE:BEGIN -->"
END = "<!-- ASTE:END -->"

_BLOCK = re.compile(rf"{re.escape(BEGIN)}.*?{re.escape(END)}", re.S)


def render_mode_block() -> str:
    core_rules = load_rules().core_rules
    rules = "\n".join(f"{index}. {rule}" for index, rule in enumerate(core_rules, start=1))
    return (
        "## ASTE-Modus (ASTE-100 Kern)\n\n"
        "Schreibe nach diesen 10 Regeln:\n\n"
        f"{rules}\n\n"
        "Vollständige Spezifikation: ASTE-100. Prüfen mit `aste check`."
    )


def _markers_intact(text: str) -> bool:
    tokens = re.findall(rf"({re.escape(BEGIN)}|{re.escape(END)})", text)
    if len(tokens) % 2:
        return False
    return all(token == (BEGIN if index % 2 == 0 else END) for index, token in enumerate(tokens))


def _replace_blocks(old: str, marker: str) -> str:
    """Ersetzt den ersten Block durch den neuen und entfernt weitere alte Blöcke."""
    match = _BLOCK.search(old)
    if not match:
        return old
    rest = _BLOCK.sub("", old[match.end():])
    rest = re.sub(r"\n{3,}", "\n\n", rest)
    return old[: match.start()] + marker + rest


def install(path: Path, block: str, prefix: str = "") -> bool:
    """Schreibt den Block zwischen Markern. True, wenn die Datei sich geändert hat."""
    old = path.read_text(encoding="utf-8") if path.exists() else None
    marker = f"{BEGIN}\n{block}\n{END}"

    if old is None:
        new = prefix + marker + "\n"
    else:
        if not _markers_intact(old):
            print(
                f"Fehler: unvollständige ASTE-Marker in {path}. Nichts geändert.",
                file=sys.stderr,
            )
            return False
        if _BLOCK.search(old):
            new = _replace_blocks(old, marker)
        else:
            new = old.rstrip() + "\n\n" + marker + "\n"

    if new == old:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(new, encoding="utf-8")
    return True
