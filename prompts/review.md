[**English**](review.md)  ·  [**简体中文**](review.zh-CN.md)  ·  [← Home](../README.md)

# Check the work

Protect the test, audit claims, write for a reader, and revise with care.

[19 Protect the test that judges the change](#p19)  ·  [20 Audit numbers and citations](#p20)  ·  [21 Write around a reader’s question](#p21)  ·  [22 Recover from a near miss](#p22)  ·  [23 Challenge a recommendation fairly](#p23)  ·  [24 Merge feedback without losing the goal](#p24)

<a id="p19"></a>

## 19 · Protect the test that judges the change

Move a fictional playlist item and undo it. The item identity, order and count should recover, even after reload.

```text
Before editing, identify the design assumption most likely to break [workflow].
Save a baseline check outside the change.
Use a disposable fixture.
Run the user journey, test an invariant across generated inputs, and compare the old and new outputs where behavior should agree.
Apply only review rules triggered by this change.
Describe any necessary change to the scoring rules separately.
Return evidence from the final state.
```

<a id="p20"></a>

## 20 · Audit numbers and citations

In a synthetic 60-lap test, 54 finished laps and a 51-lap clean subset are different denominators. Label the metric using each.

```text
Review [draft] in read-only mode.
Recompute totals and subgroup counts from [official input].
For every major claim, find its primary source, location, units, and denominator.
Cross-check the abstract, text, tables, figures, appendix, and bibliography both ways.
Identify subset rules.
Separate measured findings, cited explanations, and hypotheses.
Return a table of discrepancies with original value, evidence, and proposed correction.
```

<a id="p21"></a>

## 21 · Write around a reader’s question

A reader should be able to explain why each step follows the previous one. Keep internal working notes separate from the published text.

```text
Write for [reader] who needs to understand [question] in order to [action].
Use one concrete example throughout.
At each step show the input, action, output, and how we know it worked.
Let the unresolved issue motivate the next step.
Introduce a term only when it helps distinguish something.
Match [reference passages] on structure and specificity.
Deliver the finished text and a separate note for facts that need checking.
```

<a id="p22"></a>

## 22 · Recover from a near miss

Try changing the order of evidence in one version and the level of detail in another. Ask which one makes the conclusion easier to judge.

```text
Compare my original goal, [liked example], and [current attempt].
What did you optimize for?
Which assumption could explain the mismatch?
Pick two plausible causes.
Show a short alternative for each, changing one thing at a time.
Keep the facts and constraints fixed.
Explain which choice each sample tests.
After I choose, apply it consistently to the entire affected passage.
```

<a id="p23"></a>

## 23 · Challenge a recommendation fairly

Ask for the evidence that would change a recommendation. This gives disagreement a concrete test.

```text
My current guess is [X] because [Y].
Check Y against primary evidence.
Evaluate the strongest rival using the same criteria and identify the observation most likely to reverse your recommendation.
State what changed in your view and why.
If the original conclusion still holds, explain which evidence carries it.
If uncertain, perform the most informative feasible check.
```

<a id="p24"></a>

## 24 · Merge feedback without losing the goal

Adding keyboard controls to a demo should preserve the touch path. Try both before calling it done.

```text
Here is an update to the existing task.
Compare it with the original goal, earlier decisions, candidates, evidence, and constraints.
Which parts does it actually change?
Retain everything still relevant.
Mark explicit conflicts and why a choice moved.
Deliver one integrated current version, preserving prior decisions unless the new information affects them.
```

---

[Keep what works →](learn.md)  ·  [Tools and sources](../docs/sources.md)
