[**English**](sources.md)  ·  [**简体中文**](sources.zh-CN.md)  ·  [← Home](../README.md)

# Open-source tools and primary sources

Pick one project that matches the problem. These independent projects are reading material. The prompt library runs locally without them. Read the code, permissions and license before adopting any third-party skill.

## Repositories

| Project | Where to start |
| --- | --- |
| [Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack/skills) | Start with [reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) for vocabulary, [sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) for methods, [correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) for recurring mistakes and [benchmark-checklist](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md) for measurement. |
| [XQCtranslator](https://github.com/VedSoni-dev/XQCtranslator) | Read the [skill](https://github.com/VedSoni-dev/XQCtranslator/tree/main/skills/xqc-translator) to see how a spoken symptom becomes a technical request with assumptions labeled. |
| [Wishful Prompting](https://github.com/dlxeva/wishful-prompting-field-notes) | Chinese and English notes with timestamps. Compare the original wish to the revised instruction. |
| [xQc vibe coding](https://github.com/ctlst/xqc-vibe-coding) | Trace how the task changed over the course of a stream. |
| [xqcstack](https://github.com/lucifertrj/xqcstack) | A playful take on the stream. Use the examples to discuss when a forceful request actually adds information. |
| [Matt Pocock’s skills](https://github.com/mattpocock/skills) | Try [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) when a decision has several dependencies. Let the agent read the code to answer factual questions. |
| [Weaponized Curiosity](https://github.com/AyushRajSinghParihar/weaponized-curiosity) | Start with evidence that could reverse the decision. Set a research budget. |
| [Academic Writing Skills](https://github.com/WenyuChiou/academic-writing-skills) | Read the [December changelog](https://github.com/WenyuChiou/academic-writing-skills/blob/main/CHANGELOG.md). Separate read-only review from edits. The manuscript check covers TeX, Word and Markdown. The citation reconciler covers Word, Markdown and text. |
| [Agentic Algorithm Engineering](https://github.com/CHSZLab/AgenticAlgorithmEngineering) | Heidelberg’s [worked examples](https://chszlab.github.io/AgenticAlgorithmEngineering/) connect predictions, benchmarking, correctness and reviewable patches. |
| [autoresearch](https://github.com/karpathy/autoresearch) | The [experiment brief](https://github.com/karpathy/autoresearch/blob/master/program.md) sets a fixed time budget, editable surface and metric. Adapt the constraints to your hardware. |
| [Anthropic Skills](https://github.com/anthropics/skills) | Use the [prompt audit](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md) as a reference when evaluating old instructions after a model upgrade. |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Run comparable test cases across prompt versions. Use explicit assertions and inspect failures. |
| [skill-distill](https://github.com/sybil-solutions/skill-distill) | Replay a successful task with a new model and a written procedure. Locate the earliest divergence. |
| [GEPA](https://github.com/gepa-ai/gepa) | See the [agent skill guide](https://github.com/gepa-ai/gepa/blob/main/docs/docs/guides/agent-skill.md) for optimizing instructions using scores and diagnostic feedback. |
| [Harness²](https://github.com/google-research/harness2) | Google Research combines evidence from alternative agent configurations within a task and carries lessons to later tasks. [Research preprint](https://arxiv.org/abs/2610.14224). |

## Model guides and background research

The [field guide](guide.md) cites experiments and development reports in context. These living guides and earlier studies add background.

- [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices) · Test one instruction at a time. Keep model settings fixed.
- [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#independent-judgment) · Reconsider a conclusion based on evidence when challenged.
- [Codex](https://developers.openai.com/codex/learn/best-practices) · Goal, context, constraints and a way to check the work.
- [Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · Tune effort and instructions together. Name the stopping point.
- [Gemini](https://ai.google.dev/gemini-api/docs/prompting-strategies) · Identify constraints up front and place the exact request after long materials.
- [OpenAI](https://developers.openai.com/blog/eval-skills) · Test when a skill should activate and when it should stay idle. Inspect the artifact and trace.
- [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · Evaluate end state, tools and repeatability.
- [Ask or Assume?](https://aclanthology.org/2026.findings-emnlp.15/) · Findings of EMNLP 2026. Clarifying underspecified coding tasks.
- [AGENTS.md](https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd) · ICLR 2026 MemAgents workshop. Study the cost of context files.
- [Alternative approaches](https://arxiv.org/html/2608.01347v6) · Preprint on requiring a model to compare approaches in coding tasks. Distinguish written comparisons from runnable prototypes.
- [Research notes](https://xinyadu.github.io/blog/claude-code-sabotage.html) · Preliminary observations on how framing affects coding behavior. Measure outcomes as well as time.

## Community discussions

These posts show where practitioners agree and disagree. For measured results, see the individual studies linked in the field guide.

### Getting from a hunch to a request

- [Lauren Tan](https://x.com/poteto/status/2132279889122476512) · Vocabulary, concepts and mental models
- [Carlos Noriega](https://x.com/carlosnoriega/status/2132438197300789485) · The clip where xQc imagines a translator
- [drahirt](https://x.com/drahirt/status/2132409581922070632) · Another post of the exchange
- [Lauren](https://x.com/poteto/status/2132280461514924209) · Her recommendation of reframe and sharpen
- [Lauren](https://x.com/poteto/status/2132371862160347289) · The diegetic UI example
- [Alex](https://x.com/alexmichael/status/2132289701050532012) · Ten-minute edit. Jump to 02:33 for fun, 05:51 for live tuning or 08:04 for rough prototypes.
- [Thariq](https://x.com/trq212/status/2132202069406994826) · Interviews and interactive mockups
- [Lauren](https://x.com/poteto/status/2132243920314872156) · How tangible feedback changes the request
- [Thariq](https://x.com/trq212/status/2132248324430610777) · How much detail a brief needs
- [Thariq](https://x.com/trq212/status/2131482656366121032) · Talking over a whiteboard video
- [A dictation workflow](https://x.com/cu30rry_/status/2129175199098569118) · Restate a spoken request, then add terminology

### Running and checking agents

- [BaoYu](https://x.com/dotey/status/2127850035110912220) · Delegate a complete task with feedback
- [BaoYu](https://x.com/dotey/status/2128204210994925990) · Review designs and run code
- [BaoYu](https://x.com/dotey/status/2128218433359606181) · Isolate concurrent work
- [Thariq](https://x.com/trq212/status/2132210603976782300) · When to split independent work
- [ThePrimeagen](https://x.com/ThePrimeagen/status/2132227433277349985) · Capture state inside the product
- [Lauren](https://x.com/poteto/status/2131783153215766591) · Replay seeds and properties for games
- [Lauren](https://x.com/poteto/status/2126754224843473374) · Try a large improvement target
- [Lauren](https://x.com/poteto/status/2128595523787431957) · Measure which instructions earn their place
- [Thariq](https://x.com/trq212/status/2127804892097994848) · Stable project judgment in AGENTS.md
- [Case selection](https://x.com/mattpocockuk/status/2122618527840354327) · Try the most demanding real input
- [Hacker News](https://news.ycombinator.com/item?id=50611593) · Discussion of algorithm experiments

### Evidence and memory

- [Ethan Mollick](https://x.com/emollick/status/2130764603239870561) · Biased search queries
- [Sarah Wooders](https://x.com/sarahwooders/status/2130134073125527908) · What should become agent memory?
- [Cross-client context](https://x.com/xiaohuiyuan/status/2125549864239136986) · Working across tools
- [Independent judgment](https://x.com/yxhueimie/status/2125462274597060957) · How to handle pushback
- [Paper review](https://x.com/CommunismHaruh1/status/2132093117486727336) · Audit evidence while editing
- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1y69iyt/for_professionals_with_1000_hours_of_claude/) · Short state files and long projects
- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1y2qpdd/whats_one_small_trick_that_changed_how_you_use/) · Ask what information is missing
- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ydksyf/about_a_year_in_how_do_you_actually_get_good_at/) · Work backward from a near miss
- [r/codex](https://www.reddit.com/r/codex/comments/1ykqzmk/psa_new_model_new_instructions/) · Revisit instructions after a model change
