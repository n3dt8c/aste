"""Kommandozeile für ASTE-100."""

from __future__ import annotations

import argparse

from aste import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aste",
        description="ASTE-100 - Vereinfachte Technische Sprache für Agenten.",
    )
    parser.add_argument("--version", action="version", version=f"aste {__version__}")
    try:
        parser.parse_args(argv)
    except SystemExit as exc:  # --version and --help exit through argparse
        return int(exc.code or 0)
    return 0
