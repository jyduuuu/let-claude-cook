[**English**](research.md)  ·  [**简体中文**](research.zh-CN.md)  ·  [← Home](../README.md)

# Research and experiments

Choose evidence, compare explanations, and decide which experiment to run.

[07 Borrow an expert’s blank worksheet](#p07)  ·  [08 Search before guessing the answer](#p08)  ·  [09 Choose what to investigate next](#p09)  ·  [10 Read a paper as a decision](#p10)  ·  [11 Distinguish an edit from a weak baseline](#p11)  ·  [12 Find where memory failed](#p12)

<a id="p07"></a>

## 07 · Borrow an expert’s blank worksheet

Send the two paragraphs separately. A useful row names a decision, a source location and an observation that would change the decision.

```text
First turn.
I need to decide [question].
Give me an empty worksheet with the few questions most likely to change that decision.
For each, explain where to look and what different observations would mean.
Save your verdict for the next turn.

Second turn.
Here is my observation about one row.
Independently fill in the worksheet from [sources], show where our judgments differ, and point me to the single passage most worth reading myself.
```

<a id="p08"></a>

## 08 · Search before guessing the answer

Searching for “slow releases” collects failure examples. To estimate how often releases regress, first define all eligible releases.

```text
Investigate [phenomenon] in [population and time window].
Start with neutral queries about the object, metric, and data source.
Keep guessed values and causes out of the sampling queries.
State inclusion rules.
Then search for evidence for and against competing explanations.
Keep targeted examples separate from the sample used to estimate frequency.
Show actual queries that shaped the result, denominators, and likely blind spots.
```

<a id="p09"></a>

## 09 · Choose what to investigate next

Try the hardest representative file before spending an afternoon comparing feature lists.

```text
Compare [options] for [use case] under [constraints].
Identify the uncertainty most likely to reverse the ranking.
Spend [budget] checking it against primary sources and a small practical test.
Expand the search only when another unresolved point could change the choice.
Apply the same criteria to each option.
Separate verified facts, estimates, and open questions.
Tell me when to revisit the decision.
```

<a id="p10"></a>

## 10 · Read a paper as a decision

If a method gets more attempts, rerun the baseline with the same attempt budget before crediting the method.

```text
I am deciding whether to reproduce [claim].
Locate its strongest falsifiable version in the paper.
Check the publication status, methods, appendix, and available implementation.
Trace the central number to its table, sample, and baseline.
Which variable changed, and what changed alongside it?
Propose a rival explanation and the smallest comparison where the predictions diverge.
Tell me how each outcome affects the decision.
```

<a id="p11"></a>

## 11 · Distinguish an edit from a weak baseline

Use a fictional city changing its mascot. A neighboring city should keep its own mascot.

```text
Pair examples by fact and wording before and after [edit].
Check that paraphrases preserve meaning.
Score the original question and paraphrases against the old target before the edit and the new target afterward.
Keep neighboring facts on their original targets.
Separate pre-existing misses, retained old answers, and newly unrelated answers.
Show one real pair per observed transition, denominators, and the strongest counterexample.
Separate behavioral evidence from hypotheses about internals.
```

<a id="p12"></a>

## 12 · Find where memory failed

Improvement with verified context points upstream. If the correct text was present all along, check recency, conflicts, and execution conditions.

```text
Start with a failure where a preference was current and relevant.
Was it recorded, retrieved, included in the final context, and followed?
Check for newer conflicting instructions.
Fix the model, question, context position, and remaining inputs.
Compare normal retrieval, supplying the verified preference directly, and supplying equally long unrelated text.
Repeat on successes, failures, and a superseded preference.
Show the first divergence, a counterexample, and the next test.
```

---

[Build and debug →](build.md)  ·  [Tools and sources](../docs/sources.md)
