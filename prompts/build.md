[**English**](build.md)  ·  [**简体中文**](build.zh-CN.md)  ·  [← Home](../README.md)

# Build and debug

Get something playable, record a failure, and measure a change.

[13 Prototype the part you can judge](#p13)  ·  [14 Build a tuning panel](#p14)  ·  [15 Make a single run inspectable](#p15)  ·  [16 Turn a bug into a replay](#p16)  ·  [17 Test an ambitious improvement](#p17)  ·  [18 Choose where to split work](#p18)

<a id="p13"></a>

## 13 · Prototype the part you can judge

On the same bend, compare a fixed speed display with an in-car dial. Can players read the speed and still see the exit?

```text
Build the shortest usable path from [start] to [finish].
The one thing I want to feel is [experience].
Reuse the same test scene and inputs for two rough variants that differ only in [choice].
Flag decisions that would be expensive to undo.
Leave cosmetic polish for later.
Give me a way to try both, one question to answer after trying them, and an easy way back.
```

<a id="p14"></a>

## 14 · Build a tuning panel

Try changing steering sensitivity while replaying the same corner. The panel turns a vague complaint into a setting you can share.

```text
Add a development-only panel for [behavior].
Expose the few parameters I keep changing, with labels, units, safe ranges, current values, and reset.
Save a small local preset and replay the same input or seed.
Show me how to compare two presets.
Confirm the production build keeps its previous defaults and excludes the panel.
```

<a id="p15"></a>

## 15 · Make a single run inspectable

Capture decisions exposed by the software, such as which record was selected and how a score was computed.

```text
Add a read-only inspection command keyed by [case ID].
Show sanitized raw input, observable stage outputs, scoring rule, result, model or build version, and configuration.
Compare two versions and mark the first divergence.
Demonstrate a passing and failing case.
Check that inspection preserves the official score and state.
Supply replay commands that work on fixtures.
```

<a id="p16"></a>

## 16 · Turn a bug into a replay

A saved input trace can reveal an intermittent bug that a verbal description hides.

```text
In [version and environment], [action] produced [observed] instead of [expected].
Evidence is at [file or timestamp].
Treat my suspected cause as a hypothesis.
Minimize the input, reproduce the first deviation, and save the failing test or replay seed.
Make a narrow fix and rerun the same case plus a neighboring case.
Report the before and after results, replay command, and any missing observation that would unblock diagnosis.
```

<a id="p17"></a>

## 17 · Test an ambitious improvement

Faster processing can come from skipping work. Count the records consumed and compare the actual outputs.

```text
Can we improve [metric] by an order of magnitude under [correctness, cost, hardware limits]?
Measure the baseline and estimate the bottleneck and ceiling.
Before each run, write one falsifiable prediction and why it might work.
Change one factor.
Hold workload, hardware, warm-up, and scoring fixed.
Compare outputs independently.
Keep measured improvements as reviewable patches.
Stop at [target or budget] and report trade-offs and failed ideas.
```

<a id="p18"></a>

## 18 · Choose where to split work

Two independent prototypes are easy to compare. Two workers changing the same migration need a single owner.

```text
Map dependencies for [goal].
Keep the work that shares changing state together.
Identify independent experiments with explicit inputs, outputs, resource limits, and an integration check.
If parallel work is authorized and useful, isolate writable files, ports, and test data.
Pick one integration owner.
Compare the combined result against the original end-to-end goal and account for total time and cost.
```

---

[Check the work →](review.md)  ·  [Tools and sources](../docs/sources.md)
