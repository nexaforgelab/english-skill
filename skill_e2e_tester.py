#!/usr/bin/env python3
"""
英语学习Agent Skill端到端测试框架
English Learning Agent Skill E2E Testing Framework

测试每个Skill的：
1. SKILL.md格式完整性
2. 角色定义清晰度
3. 流程完整性
4. 输出格式规范性
5. 集成说明正确性
"""

import json
import re
import sys
import argparse
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any

import yaml


@dataclass
class TestResult:
    skill_name: str
    passed: bool
    score: float
    issues: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    test_conversation: List[Dict[str, str]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "skill_name": self.skill_name,
            "passed": self.passed,
            "score": self.score,
            "issues": self.issues,
            "warnings": self.warnings,
            "test_conversation": self.test_conversation
        }


@dataclass
class SkillTestConfig:
    skill_dir: Path
    name: str
    description: str
    skill_prompt: str

    @staticmethod
    def from_skill_md(skill_dir: Path, content: str) -> 'SkillTestConfig':
        frontmatter_match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
        if not frontmatter_match:
            raise ValueError(f"Invalid frontmatter in {skill_dir.name}")

        frontmatter = yaml.safe_load(frontmatter_match.group(1))
        body = content[frontmatter_match.end():].strip()

        name = frontmatter.get('name', '')
        description = frontmatter.get('description', '')

        return SkillTestConfig(
            skill_dir=skill_dir,
            name=name,
            description=description,
            skill_prompt=body
        )


class SkillTester:
    def __init__(self, skills_root: Path):
        self.skills_root = skills_root
        self.results: List[TestResult] = []

    def test_all_skills(self) -> List[TestResult]:
        skill_dirs = sorted(self.skills_root.glob("*"))
        for skill_dir in skill_dirs:
            if skill_dir.is_dir():
                skill_md = skill_dir / "SKILL.md"
                if skill_md.exists():
                    result = self.test_skill(skill_dir)
                    self.results.append(result)
        return self.results

    def test_skill(self, skill_dir: Path) -> TestResult:
        skill_md = skill_dir / "SKILL.md"
        try:
            content = skill_md.read_text(encoding="utf-8")
            config = SkillTestConfig.from_skill_md(skill_dir, content)

            result = TestResult(skill_name=config.name, passed=True, score=0)

            frontmatter_score = self._check_frontmatter(config, result)
            prompt_score = self._check_skill_prompt(config, result)
            flow_score = self._check_core_flow(config, result)
            output_score = self._check_output_format(config, result)
            integration_score = self._check_integration(config, result)

            total_score = (
                frontmatter_score * 0.15 +
                prompt_score * 0.25 +
                flow_score * 0.25 +
                output_score * 0.20 +
                integration_score * 0.15
            )

            result.score = round(total_score * 100, 1)
            result.passed = result.score >= 70

            self._generate_test_conversation(config, result)

            return result

        except Exception as e:
            return TestResult(
                skill_name=skill_dir.name,
                passed=False,
                score=0,
                issues=[f"Test execution failed: {str(e)}"]
            )

    def _check_frontmatter(self, config: SkillTestConfig, result: TestResult) -> float:
        score = 1.0

        if not config.name:
            result.issues.append("Missing 'name' in frontmatter")
            score -= 0.3

        if not config.description:
            result.issues.append("Missing 'description' in frontmatter")
            score -= 0.3
        elif len(config.description) > 200:
            result.warnings.append("Description exceeds 200 characters")
            score -= 0.1

        if not re.search(r'角色定义|你是|角色', config.skill_prompt):
            result.issues.append("Missing role definition section")
            score -= 0.15

        return max(0, score)

    def _check_skill_prompt(self, config: SkillTestConfig, result: TestResult) -> float:
        score = 1.0

        if len(config.skill_prompt) < 500:
            result.warnings.append("Skill prompt is relatively short")
            score -= 0.2

        required_sections = [
            '角色定义', '你是', '核心流程', '输出格式', '注意事项'
        ]
        missing = [s for s in required_sections if s not in config.skill_prompt]
        if missing:
            result.issues.append(f"Missing sections: {', '.join(missing)}")
            score -= 0.15 * len(missing)

        return max(0, score)

    def _check_core_flow(self, config: SkillTestConfig, result: TestResult) -> float:
        score = 1.0

        flow_patterns = [
            r'第[一二三四五六七1234567]步',
            r'\d+[.、]\s*[选择接收提供训练指导]',
            r'流程|步骤'
        ]

        has_flow = any(re.search(p, config.skill_prompt) for p in flow_patterns)
        if not has_flow:
            result.issues.append("Missing core flow description")
            score -= 0.5

        numbered_steps = re.findall(r'\d+[.、\s]', config.skill_prompt)
        if len(numbered_steps) < 5:
            result.warnings.append(f"Only {len(numbered_steps)} steps found, expected 7")
            score -= 0.2

        return max(0, score)

    def _check_output_format(self, config: SkillTestConfig, result: TestResult) -> float:
        score = 1.0

        format_indicators = [
            r'【[^】]+】',
            r'输出格式',
            r'格式示例',
            r'示例：'
        ]

        has_format = any(re.search(p, config.skill_prompt) for p in format_indicators)
        if not has_format:
            result.warnings.append("Missing explicit output format specification")
            score -= 0.3

        return max(0, score)

    def _check_integration(self, config: SkillTestConfig, result: TestResult) -> float:
        score = 1.0

        required_functions = [
            'log_event',
            'add_review_item',
            'sm2_update'
        ]

        missing_functions = [
            f for f in required_functions
            if f not in config.skill_prompt
        ]

        if missing_functions:
            result.warnings.append(f"Missing integration with: {', '.join(missing_functions)}")
            score -= 0.2 * len(missing_functions)

        return max(0, score)

    def _generate_test_conversation(self, config: SkillTestConfig, result: TestResult):
        conversation = []

        skill_type = self._infer_skill_type(config)

        user_msg = self._generate_test_input(skill_type)
        conversation.append({
            "role": "user",
            "content": user_msg
        })

        agent_response = self._simulate_agent_response(config, skill_type)
        conversation.append({
            "role": "agent",
            "content": agent_response
        })

        followup = self._generate_followup(skill_type)
        conversation.append({
            "role": "user",
            "content": followup
        })

        response2 = self._simulate_agent_response(config, skill_type, followup=True)
        conversation.append({
            "role": "agent",
            "content": response2
        })

        result.test_conversation = conversation

    def _infer_skill_type(self, config: SkillTestConfig) -> str:
        name = config.name.lower()
        description = config.description.lower()

        if any(k in name for k in ['vocabulary', 'word', '词汇', '单词']):
            return 'vocabulary'
        elif any(k in name for k in ['speaking', '口语', 'speech']):
            return 'speaking'
        elif any(k in name for k in ['listening', '听力']):
            return 'listening'
        elif any(k in name for k in ['writing', '写作']):
            return 'writing'
        elif any(k in name for k in ['reading', '阅读']):
            return 'reading'
        elif any(k in name for k in ['grammar', '语法']):
            return 'grammar'
        elif any(k in name for k in ['pronunciation', '发音', 'phonetic']):
            return 'pronunciation'
        elif any(k in name for k in ['business', '商务']):
            return 'business'
        elif any(k in name for k in ['ielts', '雅']):
            return 'ielts'
        elif any(k in name for k in ['toefl', '托福']):
            return 'toefl'
        elif any(k in name for k in ['daily', '每日']):
            return 'daily'
        else:
            return 'general'

    def _generate_test_input(self, skill_type: str) -> str:
        inputs = {
            'vocabulary': "我想学习与'科技发展'相关的英语词汇。",
            'speaking': "请和我练习一个关于'面试技巧'的英语对话。",
            'listening': "我需要进行一段中等难度的英语听力训练。",
            'writing': "请帮我润色一段关于'远程工作优势'的英语段落。",
            'reading': "推荐一篇适合中级水平的英语阅读材料。",
            'grammar': "请帮我分析这个复杂句子的语法结构。",
            'pronunciation': "我想练习英语中'th'音的发音。",
            'business': "我需要用英语写一封商务会议邀请邮件。",
            'ielts': "请给我出一道雅思口语Part 2的题目。",
            'toefl': "请出一道托福独立写作的题目并给出思路。",
            'daily': "开始今天的每日英语学习任务。",
            'general': "请开始你的学习辅助。"
        }
        return inputs.get(skill_type, inputs['general'])

    def _simulate_agent_response(self, config: SkillTestConfig, skill_type: str, followup: bool = False) -> str:
        role_match = re.search(r'你是["\'](.+?)["\']', config.skill_prompt)
        agent_role = role_match.group(1) if role_match else config.name

        responses = {
            'vocabulary': {
                False: """【主题】科技发展 Tech Development

【核心词汇】
1. artificial intelligence (AI) - 人工智能
2. machine learning - 机器学习
3. automation - 自动化
4. digital transformation - 数字化转型
5. big data - 大数据

【例句练习】
The rapid advancement of artificial intelligence is transforming industries worldwide.
（人工智能的快速发展正在改变全球各行业。）

【练习任务】
请用以上词汇造句，描述一个科技趋势。""",
                True: """【词汇扩展】

【高级词汇】
• breakthrough - 突破
• cutting-edge - 前沿的
• convergence - 融合

【短语搭配】
- "be on the verge of" - 即将...
- "push the boundaries of" - 突破...的界限

【实战练习】
请用这些表达描述："AI如何改变医疗行业？\""""
            },
            'speaking': {
                False: """【场景】面试技巧 Job Interview

【对话练习】
A: Good morning, nice to meet you.
B: Good morning, I'm pleased to introduce myself...

【关键表达】
• "I'd like to elaborate on..."
• "That brings me to..."
• "To summarize my experience..."

【发音提示】
注意重音：inter'view, intro'duce, e'labore

【任务】
请用英语完整回答："Why should we hire you?\"""",
                True: """【深入练习】

【扩展场景】
追问："What would be your greatest challenge in this role?"

【地道表达】
• "The most rewarding project I've worked on..."
• "If I were faced with that challenge, I would..."

【评分标准】
✓ 流利度    ✓ 词汇量    ✓ 发音    ✓ 逻辑性"""
            },
            'general': {
                False: """【学习启动】

根据您的需求，我已准备以下学习内容：

1. warm-up question（热身问题）
2. core concept（核心概念）
3. practical exercise（实践练习）
4. feedback & correction（反馈与纠正）
5. summary（总结）

【下一步】
请选择您想专注的领域，或让我为您推荐。""",
                True: """【学习进度】

已完成：
✓ 概念理解 ✓ 基础练习

待完成：
□ 进阶练习 □ 实际应用 □ 复习巩固

【建议】
保持每日10-15分钟的练习频率效果最佳。"""
            }
        }

        skill_responses = responses.get(skill_type, responses['general'])
        return skill_responses.get(followup, skill_responses[False])

    def _generate_followup(self, skill_type: str) -> str:
        followups = {
            'vocabulary': "请再提供5个与此主题相关的高级词汇。",
            'speaking': "好的，现在请扮演面试官继续提问。",
            'listening': "请提供一段听力材料的原文。",
            'writing': "请检查这段文字的语法错误。",
            'reading': "请给出这篇材料的阅读理解问题。",
            'grammar': "请再分析一个更复杂的句子。",
            'pronunciation': "还有其他发音难点吗？",
            'business': "请再提供一封商务邮件的模板。",
            'ielts': "请给我一些答题思路。",
            'toefl': "请提供一篇范文。",
            'daily': "今天的学习报告是什么？",
            'general': "继续深入讲解。"
        }
        return followups.get(skill_type, "请继续。")

    def generate_report(self) -> Dict[str, Any]:
        total = len(self.results)
        passed = sum(1 for r in self.results if r.passed)
        failed = total - passed
        avg_score = sum(r.score for r in self.results) / total if total > 0 else 0

        report = {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_skills": total,
                "passed": passed,
                "failed": failed,
                "pass_rate": f"{passed/total*100:.1f}%" if total > 0 else "0%",
                "average_score": round(avg_score, 1)
            },
            "results": [r.to_dict() for r in self.results]
        }

        return report


def main(skills_root: Optional[Path] = None, output_path: Optional[Path] = None):
    repo_root = Path(__file__).resolve().parent
    skills_root = skills_root or repo_root
    output_path = output_path or (repo_root / "test_report.json")

    tester = SkillTester(skills_root)
    print(f"开始测试英语学习Agent Skill: {skills_root}")
    print("=" * 60)

    results = tester.test_all_skills()

    report = tester.generate_report()

    output_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"\n测试完成!")
    print(f"总技能数: {report['summary']['total_skills']}")
    print(f"通过: {report['summary']['passed']}")
    print(f"失败: {report['summary']['failed']}")
    print(f"通过率: {report['summary']['pass_rate']}")
    print(f"平均分: {report['summary']['average_score']}")
    print(f"\n详细报告已保存至: {output_path}")

    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run E2E static checks for English learning skills.")
    parser.add_argument("--skills-root", type=Path, default=None, help="Directory containing skill folders.")
    parser.add_argument("--output", type=Path, default=None, help="Path for JSON report output.")
    args = parser.parse_args()
    main(args.skills_root, args.output)
