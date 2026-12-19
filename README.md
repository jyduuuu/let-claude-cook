[**English**](README.md)　/　[**简体中文**](README.zh-CN.md)　·　[All prompts](docs/index.md)　·　[Toolbox](docs/sources.md)

![Let Claude Cook — prompt field guide with xQc on stream](assets/cover.png)

# Let Claude Cook

**A field guide to turning rough ideas into requests you can test.** Thirty-one prompts for coding, research and writing, with a worked example from a racing game. Pick one and paste it into the assistant you use. The title is a stream joke. The prompts work as plain text.

## Start with one sentence

“There’s too much stuff on the screen.” Do players need a better view of the road, a dashboard that feels real, or a warning they can actually see? Each answer suggests a different change. Try this with a screenshot, a voice note, or a rough description.

```text
What are the two most plausible meanings of my complaint?
Show me one concrete change for each, using my example.
Teach me the term that would help me tell them apart.
What could I try in five minutes to decide which one I meant?
```

This question grew out of [xQc’s conversation with Lauren Tan](https://x.com/carlosnoriega/status/2132438197300789485). Lauren later [recommended two skills](https://x.com/poteto/status/2132280461514924209). [Reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) helps you identify the problem. [Sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) helps you design the next test.

## Pick the problem in front of you

| Situation | Go straight to a prompt |
| --- | --- |
| I can describe a feeling | [Translate a rambling idea](prompts/ask.md#p01) · [Learn words that change the design](prompts/ask.md#p02) · [Interview me where it matters](prompts/ask.md#p04) |
| I need trustworthy evidence | [Borrow an expert’s blank worksheet](prompts/research.md#p07) · [Search before guessing the answer](prompts/research.md#p08) · [Read a paper as a decision](prompts/research.md#p10) |
| I need to rethink a finished paper | [Rethink a finished paper](prompts/learn.md#p31) |
| I need a working prototype | [Prototype the part you can judge](prompts/build.md#p13) · [Build a tuning panel](prompts/build.md#p14) · [Turn a bug into a replay](prompts/build.md#p16) |
| The output feels off | [Protect the test that judges the change](prompts/review.md#p19) · [Recover from a near miss](prompts/review.md#p22) · [Merge feedback without losing the goal](prompts/review.md#p24) |
| I want to repeat a success | [Hand off a long project](prompts/learn.md#p25) · [Run a fair prompt comparison](prompts/learn.md#p28) · [Distill a successful session](prompts/learn.md#p29) |

## Three ways to read

- **Follow a case** · [From a vague wish to a useful test](docs/guide.md) follows a lap from the first complaint to a repeatable test. It also explains the evidence behind blank worksheets, neutral search queries and independent checks.
- **Browse all 31** · [Full prompt index](docs/index.md) links to every example and copyable block. Each prompt stands on its own. Replace the bracketed text, add a concrete example, and keep only the constraints that matter.
- **Go to the sources** · [Tools and reading list](docs/sources.md) covers the projects, model guides, experiments and community discussions behind the collection. The field notes focus on 15 November to 15 December 2026.

## Search offline

You can read every prompt on GitHub. For local search, download or clone this repository and run the following commands from its root with Python 3.9 or newer. The script reads the Markdown files, uses only the standard library and makes no network requests.

```sh
python3 cook.py                 # List the prompts
python3 cook.py --find replay   # Search examples and text
python3 cook.py 13              # Print only the prompt
python3 cook.py --zh 13         # Same prompt in Chinese
python3 cook.py --check         # Check both collections
```

Numbers match across languages. A search with no results exits with status 1. The script prints text. You decide what to share with a model.

## Contribute a useful failure

A good contribution shows a rough request, what went wrong, a revised prompt, and a check that would catch the failure. Use invented or openly licensed examples, strip identifying details and metadata, update both languages and the index, then run `python3 cook.py --check`.

## Credits and license

[MIT](LICENSE) covers the original text and code. The cover includes a still from the [public xQc clip shared by Carlos Noriega](https://x.com/carlosnoriega/status/2132438197300789485), around 00:32. The cover image is excluded from the MIT grant. Linked projects retain their own licenses. This is an independent community guide.
