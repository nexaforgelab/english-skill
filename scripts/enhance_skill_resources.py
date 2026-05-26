#!/usr/bin/env python3
"""Generate professional resource scaffolds for every English skill."""

from __future__ import annotations

import argparse
import json
import stat
import sys
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from english_skill_runtime import (  # noqa: E402
    CATEGORY_LIBRARY,
    ENHANCEMENT_END,
    ENHANCEMENT_START,
    default_profile,
    extract_output_labels,
    infer_category,
    parse_frontmatter,
)


RUN_SCRIPT = '''#!/usr/bin/env python3
from pathlib import Path
import sys


def _find_repo_root(start: Path) -> Path:
    for candidate in [start, *start.parents]:
        if (candidate / "english_skill_runtime.py").exists():
            return candidate
    raise SystemExit("Cannot locate english_skill_runtime.py from this skill directory.")


SKILL_DIR = Path(__file__).resolve().parents[1]
ROOT = _find_repo_root(SKILL_DIR)
sys.path.insert(0, str(ROOT))

from english_skill_runtime import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main(default_skill_dir=SKILL_DIR))
'''


VALIDATE_SCRIPT = '''#!/usr/bin/env python3
from pathlib import Path
import sys


def _find_repo_root(start: Path) -> Path:
    for candidate in [start, *start.parents]:
        if (candidate / "english_skill_runtime.py").exists():
            return candidate
    raise SystemExit("Cannot locate english_skill_runtime.py from this skill directory.")


SKILL_DIR = Path(__file__).resolve().parents[1]
ROOT = _find_repo_root(SKILL_DIR)
sys.path.insert(0, str(ROOT))

from english_skill_runtime import validate_main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(validate_main(default_skill_dir=SKILL_DIR))
'''


def yaml_quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def skill_dirs(root: Path) -> List[Path]:
    return sorted(
        path
        for path in root.iterdir()
        if path.is_dir() and (path / "SKILL.md").exists()
    )


def build_agent_yaml(profile: Dict[str, object]) -> str:
    display_name = str(profile["display_name"])
    short_description = str(profile["description"])[:120]
    default_prompt = f"请使用 {profile['skill_name']} 为我生成一次可执行的英语学习训练，并给出反馈和复习项。"
    return "\n".join(
        [
            f"display_name: {yaml_quote(display_name)}",
            f"short_description: {yaml_quote(short_description)}",
            f"default_prompt: {yaml_quote(default_prompt)}",
            "",
        ]
    )


def build_enhancement_section(profile: Dict[str, object]) -> str:
    name = profile["skill_name"]
    category = profile["category"]
    labels = "、".join(str(item) for item in profile.get("output_labels", [])[:5])
    return f"""{ENHANCEMENT_START}
## 可执行增强资源

这个 skill 已补齐专业资源层，可直接用脚本生成结构化训练、检查资源完整性，并把学习事件接入 `english_agent_core.py`。

- 运行训练：`python scripts/run_skill.py --request "你的学习需求" --level B1 --minutes 10`
- 输出 JSON：`python scripts/run_skill.py --request "你的学习需求" --format json`
- 写入学习记录和复习项：`python scripts/run_skill.py --request "你的学习需求" --record`
- 资源自检：`python scripts/validate_skill.py --format json`
- 结构化画像：`references/skill_profile.json`，包含分类 `{category}`、能力范围、流程阶段、评分维度、复习项类型和示例请求。
- UI 元数据：`agents/openai.yaml`，用于展示名称、短描述和默认启动提示。

脚本输出必须继续遵守本 skill 的原始输出格式；优先保留这些栏目：{labels or "学习目标、核心任务、反馈、复习计划"}。如果运行时需要持久化数据，使用 `log_event()` 记录会话，用 `add_review_item()` 添加复习项，用 `sm2_update()` 更新复习间隔。
{ENHANCEMENT_END}"""


def upsert_enhancement_section(skill_md: Path, profile: Dict[str, object]) -> bool:
    text = skill_md.read_text(encoding="utf-8")
    section = build_enhancement_section(profile)
    if ENHANCEMENT_START in text and ENHANCEMENT_END in text:
        start = text.index(ENHANCEMENT_START)
        end = text.index(ENHANCEMENT_END) + len(ENHANCEMENT_END)
        updated = text[:start].rstrip() + "\n\n" + section + text[end:]
    else:
        updated = text.rstrip() + "\n\n" + section + "\n"
    changed = updated != text
    if changed:
        skill_md.write_text(updated, encoding="utf-8")
    return changed


def chmod_executable(path: Path) -> None:
    mode = path.stat().st_mode
    path.chmod(mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def enhance_skill(skill_dir: Path) -> Dict[str, object]:
    skill_md = skill_dir / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    metadata, body = parse_frontmatter(text)
    name = metadata.get("name") or skill_dir.name
    description = metadata.get("description", "")
    category = infer_category(name, description)
    profile = default_profile(name, description, category)
    labels = extract_output_labels(body)
    if labels:
        profile["output_labels"] = labels[:8]

    for dirname in ["scripts", "references", "agents"]:
        (skill_dir / dirname).mkdir(exist_ok=True)

    files_written = []
    run_path = skill_dir / "scripts" / "run_skill.py"
    validate_path = skill_dir / "scripts" / "validate_skill.py"
    profile_path = skill_dir / "references" / "skill_profile.json"
    agent_path = skill_dir / "agents" / "openai.yaml"

    for path, content in [(run_path, RUN_SCRIPT), (validate_path, VALIDATE_SCRIPT)]:
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
            files_written.append(str(path.relative_to(ROOT)))
        chmod_executable(path)

    profile_text = json.dumps(profile, ensure_ascii=False, indent=2) + "\n"
    if not profile_path.exists() or profile_path.read_text(encoding="utf-8") != profile_text:
        profile_path.write_text(profile_text, encoding="utf-8")
        files_written.append(str(profile_path.relative_to(ROOT)))

    agent_text = build_agent_yaml(profile)
    if not agent_path.exists() or agent_path.read_text(encoding="utf-8") != agent_text:
        agent_path.write_text(agent_text, encoding="utf-8")
        files_written.append(str(agent_path.relative_to(ROOT)))

    if upsert_enhancement_section(skill_md, profile):
        files_written.append(str(skill_md.relative_to(ROOT)))

    return {
        "skill": name,
        "category": category,
        "files_written": files_written,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Enhance every skill with scripts, references, and agent metadata.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--report", default="")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    results = [enhance_skill(path) for path in skill_dirs(root)]
    summary = {
        "root": str(root),
        "skill_count": len(results),
        "updated_file_count": sum(len(item["files_written"]) for item in results),
        "results": results,
    }

    payload = json.dumps(summary, ensure_ascii=False, indent=2)
    if args.report:
        Path(args.report).write_text(payload + "\n", encoding="utf-8")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
