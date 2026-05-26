#!/usr/bin/env python3
"""Audit resource completeness for the English skill collection."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from english_skill_runtime import validate_skill  # noqa: E402


def iter_skills(root: Path):
    return sorted(path for path in root.iterdir() if path.is_dir() and (path / "SKILL.md").exists())


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit enhanced skill resource packages.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--output", default="")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    results = [validate_skill(path) for path in iter_skills(root)]
    summary = {
        "root": str(root),
        "skill_count": len(results),
        "passed": sum(1 for result in results if result["passed"]),
        "failed": sum(1 for result in results if not result["passed"]),
        "results": results,
    }

    if args.format == "json":
        text = json.dumps(summary, ensure_ascii=False, indent=2) + "\n"
    else:
        lines = [
            f"Skill resource audit: {summary['passed']}/{summary['skill_count']} passed",
        ]
        for result in results:
            status = "PASS" if result["passed"] else "FAIL"
            name = Path(result["skill_dir"]).name
            if result["missing_or_failed"]:
                lines.append(f"{status} {name}: {', '.join(result['missing_or_failed'])}")
            else:
                lines.append(f"{status} {name}")
        text = "\n".join(lines) + "\n"

    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
