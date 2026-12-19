"""Kommandozeile für ASTE-100."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from aste import __version__
from aste.checks import CHECKS, run_checks
from aste.lib.findings import format_json, format_text
from aste.mode import install, render_mode_block
from aste.rules import load_rules
from aste.texts import DEMO_TEXT, SKILL_PREFIX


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

    p_score = sub.add_parser("score", help="Zusammenfassung: bestandene Prüfungen")
    p_score.add_argument("path", nargs="?", help="Datei oder - für stdin")

    sub.add_parser("rules", help="Alle Prüfungen auflisten")

    p_glossary = sub.add_parser("glossary", help="Glossar anzeigen oder nachschlagen")
    p_glossary.add_argument("word", nargs="?", help="Ein Wort nachschlagen")

    p_mode = sub.add_parser("mode", help="ASTE-Modus ausgeben oder installieren")
    p_mode.add_argument("--install", action="store_true", help="In AGENTS.md schreiben")
    p_mode.add_argument("--skill", action="store_true", help="Skill-Datei schreiben")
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
        try:
            return path, target.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            print(f"Fehler: Datei nicht lesbar: {path}", file=sys.stderr)
            return None
    if not sys.stdin.isatty():
        return "<stdin>", sys.stdin.read()
    demo = Path("aste-demo.md")
    try:
        if not demo.exists():
            demo.write_text(DEMO_TEXT, encoding="utf-8")
        return str(demo), demo.read_text(encoding="utf-8")
    except OSError:
        print(f"Fehler: Demo-Datei nicht schreibbar: {demo}", file=sys.stderr)
        return None


def _cmd_check(args: argparse.Namespace) -> int:
    source = _read_source(args.path)
    if source is None:
        return 2
    name, text = source
    findings = run_checks(text)
    print(format_json(findings, name) if args.json else format_text(findings, name))
    return 1 if findings else 0


def _cmd_score(args: argparse.Namespace) -> int:
    source = _read_source(args.path)
    if source is None:
        return 2
    _, text = source
    findings = run_checks(text)
    failing = {
        check.rule_id for check in CHECKS if any(f.rule_id == check.rule_id for f in findings)
    }
    passed = len(CHECKS) - len(failing)
    percent = round(passed / len(CHECKS) * 100)
    print(f"{passed} von {len(CHECKS)} Prüfungen bestanden ({percent} %).")
    return 0


def _cmd_rules() -> int:
    for check in CHECKS:
        print(f"{check.rule_id:<6} {check.name}")
    return 0


def _cmd_glossary(word: str | None) -> int:
    glossary = load_rules().glossary
    if word:
        meaning = glossary.get(word)
        if meaning is None:
            print(f"Nicht im Glossar: {word}")
            return 1
        print(f"{word}: {meaning}")
        return 0
    for entry, meaning in glossary.items():
        print(f"- {entry}: {meaning}")
    return 0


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
    if args.command == "score":
        return _cmd_score(args)
    if args.command == "rules":
        return _cmd_rules()
    if args.command == "glossary":
        return _cmd_glossary(args.word)
    if args.command == "mode":
        return _cmd_mode(args)
    return 0


def _cmd_mode(args: argparse.Namespace) -> int:
    block = render_mode_block()
    if args.skill:
        install(Path("skills/aste/SKILL.md"), block, prefix=SKILL_PREFIX)
    elif args.install:
        install(Path("AGENTS.md"), block)
    else:
        print(block)
    return 0
