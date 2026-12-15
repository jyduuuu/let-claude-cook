[**English**](sources.md)  ·  [**简体中文**](sources.zh-CN.md)  ·  [← 首页](../README.zh-CN.md)

# 开源工具与一手资料

先按问题挑一项。这里收录的是独立项目和讨论，运行提示库只需要本地文件。第三方技能各自有许可证和权限要求，使用前可先阅读源码。

## 开源仓库

| 项目 | 值得看哪里 |
| --- | --- |
| [Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack/skills) | [reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md)找概念，[sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md)补方法，[correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)处理反复犯的错误，[benchmark-checklist](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md)检查性能测量。 |
| [XQCtranslator](https://github.com/VedSoni-dev/XQCtranslator) | 读[技能源码](https://github.com/VedSoni-dev/XQCtranslator/tree/main/skills/xqc-translator)，观察它如何把口述现象翻译成工程请求并标出推测。 |
| [Wishful Prompting](https://github.com/dlxeva/wishful-prompting-field-notes) | 中英文观察笔记附时间码。对照最初的愿望和后续指令。 |
| [xQc vibe coding](https://github.com/ctlst/xqc-vibe-coding) | 沿直播记录观察需求怎样逐步改变。 |
| [xqcstack](https://github.com/lucifertrj/xqcstack) | 直播梗衍生项目。可以拿来讨论情绪强烈的指令究竟增加了哪些信息。 |
| [Matt Pocock’s skills](https://github.com/mattpocock/skills) | 多个选择互相依赖时看看[grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)，能从代码确定的事实交给模型查。 |
| [Weaponized Curiosity](https://github.com/AyushRajSinghParihar/weaponized-curiosity) | 先看能改变判断的证据，给调研设置预算。 |
| [Academic Writing Skills](https://github.com/WenyuChiou/academic-writing-skills) | 查看[12月更新](https://github.com/WenyuChiou/academic-writing-skills/blob/main/CHANGELOG.md)。把只读审稿与改稿分开。稿件检查覆盖TeX、Word和Markdown，引用双向核对覆盖Word、Markdown和纯文本。 |
| [Agentic Algorithm Engineering](https://github.com/CHSZLab/AgenticAlgorithmEngineering) | 海德堡团队的[实例](https://chszlab.github.io/AgenticAlgorithmEngineering/)把预测、基准、正确性检查和可审查补丁串成一套流程。 |
| [autoresearch](https://github.com/karpathy/autoresearch) | [实验说明](https://github.com/karpathy/autoresearch/blob/master/program.md)固定时间、改动范围和指标。按自己的硬件调整约束。 |
| [Anthropic Skills](https://github.com/anthropics/skills) | 模型升级后，用[提示审计源码](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)对照旧指令。 |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | 用同一组样例对照不同提示版本，设置明确断言并检查失败样本。 |
| [skill-distill](https://github.com/sybil-solutions/skill-distill) | 让另一个模型带着提炼出的流程重做任务，定位首次偏差。 |
| [GEPA](https://github.com/gepa-ai/gepa) | 读[技能优化指南](https://github.com/gepa-ai/gepa/blob/main/docs/docs/guides/agent-skill.md)，学习怎样结合得分和诊断反馈改进指令。 |
| [Harness²](https://github.com/google-research/harness2) | Google Research在同一任务上对照不同Agent配置的表现，把有证据支持的经验用于后续任务。见[预印本](https://arxiv.org/abs/2610.14224)。 |

## 模型指南与研究背景

[实践手册](guide.zh-CN.md)逐项标注实验、开发复盘和原文。这里补充持续更新的官方指南和较早的相关工作。

- [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices) · 逐项测试指令，固定模型设置。
- [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#independent-judgment) · 遇到质疑时依据证据重新判断。
- [Codex](https://developers.openai.com/codex/learn/best-practices) · 说明目标、上下文、约束和验收办法。
- [Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · 同时调整推理强度和指令，明确结束条件。
- [Gemini](https://ai.google.dev/gemini-api/docs/prompting-strategies) · 重要约束前置，长材料后写具体请求。
- [OpenAI](https://developers.openai.com/blog/eval-skills) · 测试技能该触发和应保持静默的情形，检查成品和执行记录。
- [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · 评估最终状态、工具使用和可重复性。
- [Ask or Assume?](https://aclanthology.org/2026.findings-emnlp.15/) · EMNLP 2026 Findings已发表论文，讨论如何澄清信息不足的编程任务。
- [AGENTS.md](https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd) · ICLR 2026 MemAgents工作坊，考察上下文文件的成本。
- [Alternative approaches](https://arxiv.org/html/2608.01347v6) · 预印本，研究要求模型在编程时比较多种方法的影响。文字比较与实际运行多个原型是两种实验。
- [Research notes](https://xinyadu.github.io/blog/claude-code-sabotage.html) · 关于任务描述如何影响编程行为的初步观察。耗时和结果都要测。

## 社区原帖

以下讨论展示实践者的选择与分歧。帖子是经验记录，量化结果请看手册里链接的具体实验。

### 从直觉到需求

- [Lauren Tan](https://x.com/poteto/status/2132279889122476512) · 词汇、概念和思维模型
- [Carlos Noriega](https://x.com/carlosnoriega/status/2132438197300789485) · xQc想到口述翻译器的片段
- [drahirt](https://x.com/drahirt/status/2132409581922070632) · 同一段对话的另一则帖子
- [Lauren](https://x.com/poteto/status/2132280461514924209) · 本人推荐reframe与sharpen
- [Lauren](https://x.com/poteto/status/2132371862160347289) · 场景内界面示例
- [Alex](https://x.com/alexmichael/status/2132289701050532012) · 十分钟剪辑。02:33谈乐趣，05:51谈实时调参，08:04谈粗略原型。
- [Thariq](https://x.com/trq212/status/2132202069406994826) · 访谈与可交互原型
- [Lauren](https://x.com/poteto/status/2132243920314872156) · 看过成品才知道需要什么
- [Thariq](https://x.com/trq212/status/2132248324430610777) · 需求说明写到多细
- [Thariq](https://x.com/trq212/status/2131482656366121032) · 白板加口述制作原型
- [A dictation workflow](https://x.com/cu30rry_/status/2129175199098569118) · 先复述口述需求，再补术语

### 运行与检查Agent

- [BaoYu](https://x.com/dotey/status/2127850035110912220) · 完整任务与外部反馈
- [BaoYu](https://x.com/dotey/status/2128204210994925990) · 先审设计，再跑代码
- [BaoYu](https://x.com/dotey/status/2128218433359606181) · 并行工作如何隔离
- [Thariq](https://x.com/trq212/status/2132210603976782300) · 何时拆出独立线程
- [ThePrimeagen](https://x.com/ThePrimeagen/status/2132227433277349985) · 在产品内捕捉状态
- [Lauren](https://x.com/poteto/status/2131783153215766591) · 保存种子重放，验证游戏不变量
- [Lauren](https://x.com/poteto/status/2126754224843473374) · 尝试大幅性能改进
- [Lauren](https://x.com/poteto/status/2128595523787431957) · 用对照实验判断哪些规则值得保留
- [Thariq](https://x.com/trq212/status/2127804892097994848) · 把长期判断原则写进项目说明
- [Case selection](https://x.com/mattpocockuk/status/2122618527840354327) · 用棘手的真实输入测试
- [Hacker News](https://news.ycombinator.com/item?id=50611593) · 算法实验的社区讨论

### 证据与记忆

- [Ethan Mollick](https://x.com/emollick/status/2130764603239870561) · 检索词里的偏差
- [Sarah Wooders](https://x.com/sarahwooders/status/2130134073125527908) · 哪些经验值得形成记忆
- [Cross-client context](https://x.com/xiaohuiyuan/status/2125549864239136986) · 跨工具接续上下文
- [Independent judgment](https://x.com/yxhueimie/status/2125462274597060957) · 怎样回应质疑
- [Paper review](https://x.com/CommunismHaruh1/status/2132093117486727336) · 改稿时核对证据
- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1y69iyt/for_professionals_with_1000_hours_of_claude/) · 短进度文件与长期项目
- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1y2qpdd/whats_one_small_trick_that_changed_how_you_use/) · 先找缺失信息
- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ydksyf/about_a_year_in_how_do_you_actually_get_good_at/) · 从不满意的版本反推偏差
- [r/codex](https://www.reddit.com/r/codex/comments/1ykqzmk/psa_new_model_new_instructions/) · 模型升级后重新评估指令
