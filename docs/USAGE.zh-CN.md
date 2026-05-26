# 使用指南

本指南说明如何在本地、Agent 产品、学习应用或课程设计中使用 English Skill。

## 1. 基本概念

每个 skill 是一个独立学习能力包：

- `SKILL.md` 负责告诉 AI Agent “如何教学”
- `references/skill_profile.json` 负责告诉系统 “这个 skill 属于什么类型、有哪些流程和评分维度”
- `scripts/run_skill.py` 负责生成一次可执行训练会话
- `scripts/validate_skill.py` 负责检查资源是否完整
- `agents/openai.yaml` 负责 UI 展示和默认启动 prompt

根目录的 `english_skill_runtime.py` 是所有 skill 共用的运行时。它不会替代大模型，而是提供稳定的结构化会话骨架、复习项生成和学习记录接入。

## 2. 安装和验证

```bash
git clone https://github.com/nexaforgelab/english-skill.git
cd english-skill
python3 scripts/audit_skill_resources.py --format text
```

预期输出：

```text
Skill resource audit: 100/100 passed
```

## 3. 运行一个 skill

例如练习英语面试：

```bash
python3 speaking-partner/scripts/run_skill.py \
  --request "请和我练习一次英语面试，重点是自我介绍。" \
  --level B1 \
  --minutes 10
```

常用参数：

| 参数 | 说明 |
|---|---|
| `--request` | 用户学习需求 |
| `--level` | 学习者水平，如 A2、B1、B2 |
| `--minutes` | 本次训练时长 |
| `--format markdown` | 输出 Markdown，适合直接展示 |
| `--format json` | 输出 JSON，适合接入产品 |
| `--record` | 写入本地学习事件和复习项 |
| `--user-id` | 学习者 ID |

## 4. 接入学习记录和复习

`english_agent_core.py` 提供本地 SQLite 支撑：

- 用户画像：`upsert_profile()`、`get_profile()`
- 学习事件：`log_event()`
- 复习项：`add_review_item()`、`get_due_reviews()`
- 间隔重复：`sm2_update()`
- 学习报告：`weekly_report()`

运行带记录的训练：

```bash
python3 vocabulary-review/scripts/run_skill.py \
  --request "帮我复习本周学过的商务英语词汇。" \
  --user-id alice \
  --level B1 \
  --record \
  --format json
```

这会在本地生成 `english_agent.db`。该数据库已被 `.gitignore` 忽略，不会被提交。

## 5. 如何选择 skill

| 目标 | 推荐 skill |
|---|---|
| 开口练习 | `speaking-partner`, `daily-speaking`, `role-play`, `quick-qa` |
| 职场会议 | `business-english`, `meeting-speaking`, `workplace-dialogue`, `formal-expression` |
| 邮件写作 | `email-writing-agent`, `business-email-followup-agent`, `writing-coach` |
| 发音纠正 | `pronunciation-correction`, `daily-pronunciation`, `shadowing-practice`, `stress-rhythm` |
| 听力提升 | `listening-training`, `blind-listening`, `podcast-practice`, `listening-analysis` |
| 阅读提升 | `daily-reading`, `level-reading-agent`, `reading-accelerator`, `topic-reading-agent` |
| 词汇积累 | `word-hunter`, `topic-vocabulary`, `context-vocabulary`, `vocabulary-review` |
| 雅思托福 | `ielts-speaking`, `ielts-writing-agent`, `toefl-speaking-agent`, `toefl-writing` |
| 求职留学 | `job-hunting-full-agent`, `resume-polish-agent`, `study-abroad-life-agent` |

完整目录见 [Skill 目录](SKILL_CATALOG.zh-CN.md)。

## 6. 在 Agent 中使用

推荐系统 prompt：

```text
你是英语学习教练。用户提出学习目标时，先判断目标对应的 skill，再读取该 skill 的 SKILL.md 和 references/skill_profile.json。按照 skill 的核心流程输出训练任务，并在用户回答后给出反馈、评分和复习项。
```

推荐用户 prompt：

```text
我是 B1 水平的职场人，每天 15 分钟，目标是能在英文会议中自然表达。请选择合适的 skill，给我今天的训练任务，并在我回答后纠错。
```

## 7. 批量测试

```bash
python3 scripts/test_enhanced_skills.py
python3 skill_e2e_tester.py --skills-root . --output test_report_after_enhancement.json
```

## 8. 常见问题

### 这些脚本会直接生成完整作文或完整对话吗？

脚本生成的是稳定的训练会话骨架。真正的自然语言教学内容建议由大模型读取 `SKILL.md` 和 `skill_profile.json` 后生成。

### 可以接入自己的 App 吗？

可以。使用 `--format json` 获取结构化输出，然后把 `session_plan`、`assessment`、`review` 渲染到自己的产品界面。

### 可以增加音频或模板吗？

可以。为具体 skill 新增 `assets/`，例如听力音频、写作模板、评分表，再在 `SKILL.md` 中说明什么时候使用。
