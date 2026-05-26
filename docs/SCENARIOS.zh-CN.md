# 场景学习指南

这个文档回答一个更实际的问题：不同人应该怎么用这 100 个 skill 学英语？下面每个场景都包含目标、推荐 skill、学习路径和可直接复制的 prompt。

## 场景 1：职场人提升会议和邮件英语

适合：互联网、外企、跨境业务、远程协作、项目管理、销售、运营、产品经理。

目标：

- 能在英文会议中表达观点、提问、补充和总结
- 能写清楚 follow-up email、会议纪要和项目更新
- 能把中式直译改成自然职场表达

推荐 skill：

- `business-english`
- `meeting-speaking`
- `workplace-dialogue`
- `formal-expression`
- `business-email-followup-agent`
- `email-writing-agent`
- `writing-coach`

一周路径：

| Day | 重点 | Skill |
|---|---|---|
| 1 | 自我介绍和工作职责 | `speaking-partner`, `workplace-dialogue` |
| 2 | 会议中提问和确认 | `meeting-speaking` |
| 3 | 项目进展汇报 | `formal-expression`, `business-english` |
| 4 | 写 follow-up email | `business-email-followup-agent` |
| 5 | 改写中式表达 | `sentence-rewrite-agent`, `writing-coach` |
| 6 | 模拟完整会议 | `role-play`, `meeting-speaking` |
| 7 | 复盘错句和高频表达 | `vocabulary-review`, `speaking-tracking` |

可复制 prompt：

```text
我是 B1 水平职场人，每天 15 分钟。请使用 business-english、meeting-speaking 和 business-email-followup-agent，帮我设计今天的训练。主题是项目延期沟通。请先给我会议表达，再让我练习一句发言，最后生成一封 follow-up email，并把我的错句加入复习项。
```

更高阶 prompt：

```text
请模拟一个 8 分钟英文项目会议。我是项目负责人，你扮演客户和同事。目标是解释进度风险、提出解决方案、确认下一步。每轮对话后只纠正 1-2 个最影响专业度的问题，并给我更自然的替代表达。
```

## 场景 2：求职者准备英文简历和面试

适合：准备外企、海外岗位、留学申请、英文面试的人。

目标：

- 把中文简历转成专业英文表达
- 准备 Tell me about yourself、strengths、weaknesses、project experience
- 练习追问和压力面试

推荐 skill：

- `job-hunting-full-agent`
- `resume-polish-agent`
- `speaking-partner`
- `quick-qa`
- `formal-expression`
- `storytelling`

学习路径：

1. 用 `resume-polish-agent` 优化简历 bullet points。
2. 用 `storytelling` 把项目经历改成 STAR 结构。
3. 用 `speaking-partner` 模拟常规面试。
4. 用 `quick-qa` 做限时追问训练。
5. 用 `speaking-tracking` 记录卡顿、语法错误和高频中式表达。

可复制 prompt：

```text
我正在准备英文面试，目标岗位是产品经理，英语 B1。请使用 job-hunting-full-agent 和 speaking-partner，先帮我准备 60 秒英文自我介绍，再扮演面试官追问 3 个问题。每次纠错请给我更自然、更专业的版本。
```

简历 prompt：

```text
请使用 resume-polish-agent，把下面中文经历改成英文简历 bullet points。要求动词强、结果量化、适合外企产品经理岗位。中文经历如下：……
```

## 场景 3：雅思 / 托福备考

适合：雅思、托福、四六级、考研英语、中考英语等考试备考者。

目标：

- 对齐题型和评分标准
- 建立限时输出习惯
- 持续整理错题、错词和模板

推荐 skill：

- 雅思口语：`ielts-speaking`, `ielts-speaking-agent`
- 雅思写作：`ielts-writing-agent`
- 托福口语：`toefl-speaking-agent`
- 托福写作：`toefl-writing`, `toefl-writing-agent`
- 四级：`cet4-prep-agent`
- 考研：`postgraduate-english-agent`
- 冲刺：`exam-crash-agent`

雅思口语 prompt：

```text
我是雅思口语 5.5-6.0 水平，目标 6.5。请使用 ielts-speaking-agent 给我一个 Part 2 题目，准备 1 分钟，回答 2 分钟。回答后按 fluency、vocabulary、grammar、pronunciation 四项评分，并给我 3 个可复用表达。
```

托福写作 prompt：

```text
请使用 toefl-writing-agent 给我一道独立写作题。先带我做 3 分钟头脑风暴，再给出文章结构和高分表达。等我写完后，请按观点清晰度、论证展开、语言准确度和连接词使用来反馈。
```

## 场景 4：听力薄弱，听不懂真实语速

适合：看字幕能懂、关字幕就崩；听播客、会议、电影吃力的人。

目标：

- 从“看懂文本”过渡到“直接听懂声音”
- 识别连读、弱读、数字、口音和语速问题
- 建立复听和精听习惯

推荐 skill：

- `listening-training`
- `blind-listening`
- `blind-listening-agent`
- `listening-analysis`
- `podcast-practice`
- `number-practice`
- `listening-vocabulary`

训练路径：

1. `listening-level` 选择合适难度。
2. `blind-listening` 第一遍不看文本，只抓主旨。
3. `listening-analysis` 分析听不懂的原因。
4. `number-practice` 专练数字、时间、价格、日期。
5. `podcast-practice` 做真实材料泛听。

可复制 prompt：

```text
我听力 B1，看文本能懂但听不出来。请使用 blind-listening-agent 和 listening-analysis，给我一次 10 分钟盲听训练。先给材料简介和听前任务，不要直接给原文；等我回答后再逐句分析我听错的原因。
```

通勤 prompt：

```text
我每天通勤 20 分钟，想用 podcast-practice 提升听力。请按 B1 难度给我一套通勤听力流程：听前关键词、听中任务、听后复述、复听计划和需要加入复习的表达。
```

## 场景 5：口语开不了口，怕犯错

适合：能读能写但说不出来、容易卡顿、怕语法错的人。

目标：

- 降低开口压力
- 用简单句完成真实交流
- 逐步增加流利度和自信

推荐 skill：

- `confidence-training`
- `oral-simplification`
- `speaking-partner`
- `quick-qa`
- `small-talk`
- `role-play`

可复制 prompt：

```text
我英语 B1，但口语很紧张。请使用 confidence-training 和 oral-simplification，帮我把复杂想法拆成简单英文表达。主题是“介绍我的工作”。请先给我 5 个低压力句型，再和我做 5 轮对话。
```

## 场景 6：发音、连读和语调训练

适合：发音不准、读句子不自然、听不出连读弱读的人。

目标：

- 掌握常见音素和口腔动作
- 改善句子重音、节奏和语调
- 用跟读建立肌肉记忆

推荐 skill：

- `pronunciation-correction`
- `daily-pronunciation`
- `phonetic-transcription`
- `linking-practice`
- `stress-rhythm`
- `shadowing-practice`
- `speech-imitation`

可复制 prompt：

```text
请使用 pronunciation-correction 和 stress-rhythm，帮我练习这句话的发音和节奏：I would like to walk you through the project timeline. 请标出重音、连读、弱读，并给我 3 轮跟读任务。
```

影子跟读 prompt：

```text
请使用 shadowing-practice 给我一段 30 秒 B1-B2 难度的影子跟读材料。要求包含停顿标记、重音提示、跟读步骤、自检标准和复习计划。
```

## 场景 7：阅读外刊、教材和长难句

适合：想读新闻、外刊、教材、经济学人、新概念或学术文章的人。

目标：

- 提升阅读速度和理解深度
- 拆解长难句
- 把阅读词汇转化为主动词汇

推荐 skill：

- `daily-reading`
- `level-reading-agent`
- `reading-accelerator`
- `complex-sentence-agent`
- `reading-vocabulary-review`
- `topic-reading-agent`

可复制 prompt：

```text
我是 B1-B2 阅读水平，想读科技新闻。请使用 topic-reading-agent 和 reading-vocabulary-review，给我一篇短阅读材料，设计主旨题、细节题、长难句解析和 5 个可复习词汇。最后让我用英文复述 3 句话。
```

## 场景 8：写作、改写和表达升级

适合：写邮件、日记、作文、报告、社媒英文、申请材料的人。

目标：

- 写得更清楚、更自然
- 修正语法和逻辑问题
- 学会把简单表达升级为正式或地道表达

推荐 skill：

- `writing-coach`
- `writing-practice`
- `writing-logic-agent`
- `proofreading-agent`
- `sentence-rewrite-agent`
- `email-writing-agent`
- `english-diary`

可复制 prompt：

```text
请使用 writing-coach 和 proofreading-agent 批改下面这段英文。请先指出最影响理解的 3 个问题，再给我润色版本，最后把高频错误加入复习项。文本如下：……
```

表达升级 prompt：

```text
请使用 sentence-rewrite-agent，把下面 5 个简单句改成：1）日常口语版，2）正式邮件版，3）学术写作版。每个版本说明语气差异。
```

## 场景 9：留学生活和跨文化交流

适合：准备出国、刚到海外、需要处理学校/租房/就医/社交场景的人。

目标：

- 掌握真实生活场景表达
- 避免语气不合适或文化误解
- 练习求助、解释、协商和社交

推荐 skill：

- `study-abroad-life-agent`
- `scenario-dialogue`
- `situation-expression`
- `cultural-difference`
- `small-talk`

可复制 prompt：

```text
我准备去国外读书，英语 B1。请使用 study-abroad-life-agent 和 scenario-dialogue，模拟一次“向房东说明维修问题”的对话。请给我礼貌表达、可能追问和文化注意事项。
```

## 场景 10：亲子英语和兴趣学习

适合：家长、低龄学习者、想用电影歌曲新闻轻松学英语的人。

目标：

- 用轻松材料建立兴趣
- 学会日常亲子互动表达
- 从歌曲、电影和新闻中积累地道表达

推荐 skill：

- `parent-child-english`
- `song-english`
- `movie-dialogue`
- `news-interpret`
- `hot-topic-english`

亲子 prompt：

```text
请使用 parent-child-english，设计一个 10 分钟亲子英语游戏，主题是整理玩具。请给家长可直接说的英文句子、孩子可能回答的话和一个小游戏。
```

影视歌曲 prompt：

```text
请使用 movie-dialogue 和 song-english，帮我用轻松方式学习地道口语。主题是“表达惊讶和赞同”。请给我台词/歌词中的自然表达、中文解释、使用场景和模仿练习。
```

## 组合使用建议

如果你不知道选哪个 skill，可以先使用这个总 prompt：

```text
我的英语水平是 [A2/B1/B2]，目标是 [目标]，每天可用 [分钟数]。请从 English Skill 库里选择 2-4 个最合适的 skill，给我今天的训练任务、一周路径、评分标准和复习计划。
```
