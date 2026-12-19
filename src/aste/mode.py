"""ASTE-Modus: Kern-Regeln rendern und in Dateien installieren."""

from __future__ import annotations

import re
from pathlib import Path

from aste.data import CORE_RULES

BEGIN = "<!-- ASTE:BEGIN -->"
END = "<!-- ASTE:END -->"


def render_mode_block() -> str:
    rules = "\n".join(f"{index}. {rule}" for index, (_, rule) in enumerate(CORE_RULES, start=1))
    return (
        "## ASTE-Modus (ASTE-100 Kern)\n\n"
        "Schreibe nach diesen 10 Regeln:\n\n"
        f"{rules}\n\n"
        "Vollständige Spezifikation: ASTE-100. Prüfen mit `aste check`."
    )


def install(path: Path, block: str, prefix: str = "") -> bool:
    """Schreibt den Block zwischen Markern. True, wenn die Datei sich geändert hat."""
    old = path.read_text(encoding="utf-8") if path.exists() else None
    marker = f"{BEGIN}\n{block}\n{END}"

    if old is None:
        new = prefix + marker + "\n"
    else:
        match = re.search(rf"{re.escape(BEGIN)}.*?{re.escape(END)}", old, re.S)
        if match:
            new = old[: match.start()] + marker + old[match.end() :]
        else:
            new = old.rstrip() + "\n\n" + marker + "\n"

    if new == old:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(new, encoding="utf-8")
    return True
