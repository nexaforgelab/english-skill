# Contributing / 贡献指南

## 中文

欢迎贡献新的英语学习 skill、修复现有 skill、补充场景文档或改进运行脚本。

贡献前请确认：

1. 每个 skill 目录必须包含 `SKILL.md`。
2. 新 skill 应包含 `agents/openai.yaml`、`references/skill_profile.json`、`scripts/run_skill.py`、`scripts/validate_skill.py`。
3. `SKILL.md` 需要包含角色定义、核心流程、输出格式、注意事项，以及 `log_event`、`add_review_item`、`sm2_update` 的集成说明。
4. 文档新增场景时，尽量同时补中文和英文版本。
5. 提交前运行：

```bash
python3 scripts/audit_skill_resources.py --format text
python3 scripts/test_enhanced_skills.py
```

## English

Contributions are welcome: new English-learning skills, fixes, scenario guides, and runtime improvements.

Before submitting:

1. Every skill directory must contain `SKILL.md`.
2. New skills should include `agents/openai.yaml`, `references/skill_profile.json`, `scripts/run_skill.py`, and `scripts/validate_skill.py`.
3. `SKILL.md` should include role definition, core workflow, output format, guardrails, and integration notes for `log_event`, `add_review_item`, and `sm2_update`.
4. When adding scenario documentation, keep Chinese and English versions aligned when possible.
5. Run:

```bash
python3 scripts/audit_skill_resources.py --format text
python3 scripts/test_enhanced_skills.py
```
