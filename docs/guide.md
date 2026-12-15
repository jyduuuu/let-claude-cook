[**English**](guide.md)  ·  [**简体中文**](guide.zh-CN.md)  ·  [← Home](../README.md)

# From a vague wish to a useful test

Field notes from 15 November to 15 December 2026. The examples below are fictional. Each section links to a reusable prompt and to the observation that inspired it.

## 1. What does “too much stuff on screen” mean?

In [this clip](https://x.com/carlosnoriega/status/2132438197300789485), xQc imagines talking for a few minutes and having a translator turn his words into a request a game developer would understand. Lauren Tan [describes the skill](https://x.com/poteto/status/2132279889122476512) as learning vocabulary, concepts and mental models. Her [follow-up](https://x.com/poteto/status/2132280461514924209) points to two Cursor skills. Reframe helps you name the problem. Sharpen helps you find better methods for the same goal.

Imagine a racing game. A designer hears the complaint above. One player wants a clearer view of the road. Another wants to feel more like a driver. A third needs a warning to stand out. Ask for one change per hypothesis, then watch a replay of the same bend.

| Hypothesis | Change | Watch for |
| --- | --- | --- |
| Occlusion | Hide the standings during turns | Can players see the exit sooner? |
| Immersion | Put speed on the dashboard | Do players feel more present while still reading speed? |
| Visual hierarchy | Dim secondary labels when a warning appears | Is the warning noticed in time? |

The dashboard is an example of [diegetic UI](https://x.com/poteto/status/2132371862160347289). The new term earns its place because it suggests a different design. A useful learning exercise is to ask for a near miss and a term from a neighboring field. Try [02](../prompts/ask.md#p02) with a reference image, rough transcript or whiteboard video. [Thariq demonstrated the latter](https://x.com/trq212/status/2131482656366121032).

## 2. When should you write a detailed brief?

[Thariq](https://x.com/trq212/status/2132202069406994826) favors an interview, an interactive mockup, then implementation in pieces. [Lauren](https://x.com/poteto/status/2132243920314872156) wants something tangible early because her preferences develop as she tries it. A simple rule works for both. **Ask early about expensive decisions, prototype matters of taste, and test empirical questions.**

In the [Afterlight development log](https://developers.openai.com/blog/building-afterlight-with-astra), a playable room arrived in 28 minutes. A screenshot later pinpointed square artifacts on a wet floor. A day–night cycle would have belonged in the first request because it changes which lighting can be computed ahead of time. The timing is one project’s experience. What transfers is the distinction between the two decisions.

Start with a playable lap. Make steering feel good before polishing the scenery. Save the input trace and seed, expose steering response in a debug panel, and compare settings on the same corner. [The stream edit](https://x.com/alexmichael/status/2132289701050532012) covers tuning at 05:51, narrated feedback at 06:44 and a shared design brief at 07:08. Use [13–16](../prompts/build.md).

A [six-month project at Wharton](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/) found that model and platform upgrades overtook parts of its game-building pipeline. Playtesting, design intent and taste remained important. Record what made a lap enjoyable so the next session can build on it.

## 3. Build a worksheet before asking for a verdict

A [Harvard Business School article](https://aiinstitute.hbs.edu/prompting-2-0/) discusses a [September preprint](https://arxiv.org/abs/2609.16482v1) that randomized 800 people preparing for a negotiation. Mean coverage scores out of 100 were 26.54 unaided, 28.82 with chat, 29.82 with an AI-filled professional worksheet, and 33.01 starting with an empty worksheet and AI. The paper describes similar coverage for the two worksheet approaches. The clearer difference was how people participated.

Among participants who used AI, those starting with the empty worksheet requested 2.41 kinds of analysis on average, compared with 1.22 in chat and 0.96 with the prefilled version. Try this as a learning exercise. For a paper you might reproduce, ask for a blank table of claim, evidence, alternative explanation, and decisive test. Fill one row yourself before comparing notes with the model. See [07](../prompts/research.md#p07) and [10](../prompts/research.md#p10).

Sample before testing a hunch. In [Dan Shapiro’s experiment](https://www.danshapiro.com/blog/2026/12/search-smuggling/) on a single price-estimation question, 579 of 1,075 runs put a guessed price in a search. A genuine citation can come from a biased sample. For the racing game, sample all recorded laps before looking for missed warnings. Targeted searches can locate individual failures. To estimate frequency, use the original sample. See [08](../prompts/research.md#p08).

## 4. What would catch a wrong answer?

In a time trial, the leaderboard should keep the fastest valid lap. A faster invalid lap is the boundary case. Try one valid lap in 64 seconds, an invalid one in 59, and a valid one in 61. The final best time must be 61. Save the trace. Change the implementation. Replay the same trace after reload. A reviewer can now point to an actual state transition.

The [Claude Code verification report](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) describes end-to-end, property and differential tests, and reading review rules from the base branch. In a [separate 44-ticket simulation](https://claude.dev/blog/unhobbling-agent-harnesses/), mandatory repeat lookups after a refund or escalation raised cost about 23% with flat performance. Reviewing every tool call raised cost about 89% in a separate comparison. Match the check to the failure. Use [19](../prompts/review.md#p19) for code and [20](../prompts/review.md#p20) for papers.

## 5. Keep decisions short and evidence retrievable

A brief can say “keep the in-car dial because players saw the exit sooner” and point to the exact replay. Label this as a hypothesis until the comparison is run. A [practitioner discussion](https://www.reddit.com/r/ClaudeAI/comments/1y69iyt/for_professionals_with_1000_hours_of_claude/) describes a short state file. [Hatchery’s engineering experiments](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) study searching original event logs. [Sarah Wooders](https://x.com/sarahwooders/status/2130134073125527908) explains the different jobs of useful preferences, reusable procedures and on-demand knowledge. Use [25](../prompts/learn.md#p25) to write a handoff. Use [12](../prompts/research.md#p12) to diagnose a forgotten preference.

When a model changes, rerun the lap. Keep one failed example, one success, a simple task, and unseen cases. Change one instruction at a time. Blind the labels, compare the artifacts, then look at latency, rework and cost. Save the smallest improvement that survives a fresh case. [27–30](../prompts/learn.md#p27) walk through the process. The [source directory](sources.md) links the model guides and open-source tools.
