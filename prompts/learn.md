[**English**](learn.md)  ·  [**简体中文**](learn.zh-CN.md)  ·  [← Home](../README.md)

# Keep what works

Manage long projects, test instructions, and turn successful runs into skills.

[25 Hand off a long project](#p25)  ·  [26 Make a correction last](#p26)  ·  [27 Audit stale instructions after an upgrade](#p27)  ·  [28 Run a fair prompt comparison](#p28)  ·  [29 Distill a successful session](#p29)  ·  [30 Optimize from failure traces](#p30)  ·  [31 Rethink a finished paper](#p31)

<a id="p25"></a>

## 25 · Hand off a long project

Keep design intent in a short shared brief, replay inputs in a searchable archive, and repeatable setup in a procedure.

```text
Update the project’s short state file.
Keep the goal, decisions with reasons, current artifact, unresolved questions, and next executable action.
Point important numbers and decisions to sanitized source records.
Label replaced decisions.
Next session, read this first and fetch original evidence when a claim is disputed.
Separate durable preferences, reusable procedures, and one-off history.
```

<a id="p26"></a>

## 26 · Make a correction last

A failing fixture costs less attention on future runs than another paragraph every contributor must remember.

```text
Trace this recurring mistake to the first point at which it could have been caught.
Consider a type, input constraint, lint rule, fixture, or regression test.
Choose the smallest reliable guard and demonstrate it catches the old failure and allows a valid case.
If the rule requires judgment, propose a short instruction with one positive and one boundary example.
Preserve existing approval and privacy requirements.
```

<a id="p27"></a>

## 27 · Audit stale instructions after an upgrade

Test a blanket command like “always check three times” separately from a required accounting reconciliation.

```text
Inventory the instructions, skill descriptions, and tool guidance relevant to [task].
Mark stable requirements, outdated project facts, duplicates, conflicts, enforceable rules, and workarounds for older models.
Protect permissions and genuine output requirements.
Propose a minimal diff for one change, plus a task where that change might hurt.
Compare the baseline and revision with the same tools and reasoning settings before adopting it.
```

<a id="p28"></a>

## 28 · Run a fair prompt comparison

Use development cases to tune the prompt. Open held-out cases only after choosing a candidate. A small trial is a pilot.

```text
Pick a real success, a costly failure, and a simple task that should stay easy.
Reserve fresh cases.
Define artifact checks, a cost ceiling, and a decision rule before the run.
In isolated sessions change one instruction.
Hold inputs, model version, tools, permissions, reasoning setting, and starting state constant.
Repeat important trials.
Hide version labels, inspect final artifacts first, then compare time, cost, rework, and failure traces.
Report regressions and uncertainty.
```

<a id="p29"></a>

## 29 · Distill a successful session

A citation-audit skill should find a missing reference in a paper and stay idle when asked to shorten a sentence.

```text
From this sanitized successful session, identify the decisions, inputs, and checks that mattered.
Write a small reusable procedure with a trigger, a case where it should stay idle, required inputs, steps, and a finish test.
Replay the original request from a clean start with the procedure.
Compare against the reference, find the first divergence, and refine that step.
Test a new case and an unrelated task before proposing adoption.
```

<a id="p30"></a>

## 30 · Optimize from failure traces

An improved score with the wrong file selected is a reason to inspect the evaluator. Keep the original trace and artifact together.

```text
Freeze [evaluation] and [budget].
Compare a baseline with a small set of candidates that each change a prompt, tool description, or retrieval rule.
For each failure, pair the score with the observable trace and propose one targeted change.
Run it on the same development cases and retain useful changes only after checking their combined behavior.
Test once on reserved cases.
Report quality, cost, regressions, and how to restore the baseline.
```

<a id="p31"></a>

## 31 · Rethink a finished paper

A finished paper may still need a rethink, while an old note may describe a draft that has since changed. For example, a request to make one result the whole story may already have been addressed by a later version that explains how the evidence fits together.

```text
I want to rethink this paper because [concern].
Find the current manuscript, the record that says which draft is active, relevant results, and earlier decisions.
If the active version or its evidence records are unclear, say what is missing; do not infer status from filenames or dates.
State the paper's current question and connect its main claims to the evidence and reading order.
Point to the first claim or transition where a reader cannot see how the evidence supports it, or a result that does not answer the question.
Check whether the active draft, a later decision, or an existing analysis already resolves that problem.
Recommend the smallest supported change: wording, argument or figure order, research question, or further evidence.
If you find no concrete mismatch, say what the paper establishes and what remains for the author to decide.
Only suggest new evidence if an unresolved alternative could change the conclusion; name the smallest comparison and what each outcome would change.
Check old revision notes against the active draft before following them. Do not demand a full rewrite or new experiment just because another story sounds stronger.
Separate evidence from author preference and remaining questions.
```

---

[Find the right question →](ask.md)  ·  [Tools and sources](../docs/sources.md)
