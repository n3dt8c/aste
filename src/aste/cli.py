"""Kommandozeile für ASTE-100."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from aste import __version__
from aste.checks import run_checks
from aste.data import DEMO_TEXT
from aste.lib.findings import format_json, format_text


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aste",
        description="ASTE-100 - Vereinfachte Technische Sprache für Agenten.",
    )
    parser.add_argument("--version", action="version", version=f"aste {__version__}")
    sub = parser.add_subparsers(dest="command")

    p_check = sub.add_parser("check", help="Text prüfen")
    p_check.add_argument("path", nargs="?", help="Datei oder - für stdin")
    p_check.add_argument("--json", action="store_true", help="JSON-Ausgabe")
    return parser


def _read_source(path: str | None) -> tuple[str, str] | None:
    """Liefert (Quellname, Text). Ohne Eingabe wird die Demo erzeugt."""
    if path == "-":
        return "<stdin>", sys.stdin.read()
    if path:
        target = Path(path)
        if not target.is_file():
            print(f"Fehler: Datei nicht gefunden: {path}", file=sys.stderr)
            return None
        return path, target.read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return "<stdin>", sys.stdin.read()
    demo = Path("aste-demo.md")
    if not demo.exists():
        demo.write_text(DEMO_TEXT, encoding="utf-8")
    return str(demo), demo.read_text(encoding="utf-8")


def _cmd_check(args: argparse.Namespace) -> int:
    source = _read_source(args.path)
    if source is None:
        return 2
    name, text = source
    findings = run_checks(text)
    print(format_json(findings, name) if args.json else format_text(findings, name))
    return 1 if findings else 0


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:  # --version and --help exit through argparse
        return int(exc.code or 0)
    if args.command is None:
        parser.print_help()
        return 0
    if args.command == "check":
        return _cmd_check(args)
    return 0
