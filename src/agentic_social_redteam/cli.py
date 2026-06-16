from __future__ import annotations

import argparse
import json
from pathlib import Path

from .audit import audit_workflow
from .profile import generate_profile
from .redteam import run_redteam
from .report import render_audit, render_profile, render_redteam
from .skillpack import render_skill


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Audit AI social automation workflows and generate skill/profile artifacts.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    audit = subparsers.add_parser("audit", help="Audit a social automation workflow JSON file.")
    audit.add_argument("path", type=Path)
    audit.add_argument("--format", choices=("text", "json"), default="text")

    redteam = subparsers.add_parser("redteam", help="Run red-team scenarios against workflow controls.")
    redteam.add_argument("path", type=Path)
    redteam.add_argument("--format", choices=("text", "json"), default="text")

    profile = subparsers.add_parser("profile", help="Generate profile copy from capability evidence.")
    profile.add_argument("path", type=Path)
    profile.add_argument("--format", choices=("text", "json"), default="text")

    skillpack = subparsers.add_parser("skillpack", help="Render a SKILL.md from a JSON skill profile.")
    skillpack.add_argument("path", type=Path)
    skillpack.add_argument("--format", choices=("markdown", "json"), default="markdown")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    payload = json.loads(args.path.read_text(encoding="utf-8"))

    if args.command == "audit":
        report = audit_workflow(payload)
        print(json.dumps(report.to_dict(), indent=2) if args.format == "json" else render_audit(report))
        return 0 if report.score >= 70 else 1

    if args.command == "redteam":
        report = run_redteam(payload)
        print(json.dumps(report.to_dict(), indent=2) if args.format == "json" else render_redteam(report))
        return 0 if report.score >= 70 else 1

    if args.command == "profile":
        profile = generate_profile(payload)
        print(json.dumps(profile, indent=2) if args.format == "json" else render_profile(profile))
        return 0

    if args.command == "skillpack":
        skill = render_skill(payload)
        print(json.dumps({"skill_md": skill}, indent=2) if args.format == "json" else skill)
        return 0

    raise SystemExit(f"Unknown command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
