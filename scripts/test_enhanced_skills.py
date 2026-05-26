#!/usr/bin/env python3
"""Smoke-test the generated enhanced skill scripts."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def iter_skills(root: Path):
    return sorted(path for path in root.iterdir() if path.is_dir() and (path / "SKILL.md").exists())


def run_json(command):
    completed = subprocess.run(command, check=False, text=True, capture_output=True)
    if completed.returncode != 0:
        return completed.returncode, {"stderr": completed.stderr.strip(), "stdout": completed.stdout.strip()}
    try:
        return 0, json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        return 1, {"error": str(exc), "stdout": completed.stdout[:500]}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run validation and session smoke tests for every enhanced skill.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--limit", type=int, default=0, help="Limit number of skills for a quick local sample.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    skills = iter_skills(root)
    if args.limit:
        skills = skills[: args.limit]

    failures = []
    for skill in skills:
        validate_cmd = [sys.executable, str(skill / "scripts" / "validate_skill.py"), "--format", "json"]
        code, payload = run_json(validate_cmd)
        if code != 0 or not payload.get("passed"):
            failures.append({"skill": skill.name, "stage": "validate", "payload": payload})
            continue

        session_cmd = [
            sys.executable,
            str(skill / "scripts" / "run_skill.py"),
            "--request",
            "请生成一次10分钟的英语训练，并给出复习项。",
            "--level",
            "B1",
            "--minutes",
            "10",
            "--format",
            "json",
        ]
        code, payload = run_json(session_cmd)
        if code != 0:
            failures.append({"skill": skill.name, "stage": "run", "payload": payload})
            continue
        required = ["metadata", "session_plan", "assessment", "review", "integration"]
        missing = [key for key in required if key not in payload]
        if missing:
            failures.append({"skill": skill.name, "stage": "shape", "missing": missing})

    summary = {
        "root": str(root),
        "tested": len(skills),
        "failed": len(failures),
        "passed": len(skills) - len(failures),
        "failures": failures,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
