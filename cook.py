"""Browse the bilingual prompt library locally. Python 3.9+, standard library."""
import argparse
from pathlib import Path
import re
import sys

PROMPTS = Path(__file__).resolve().parent / "prompts"
CHAPTERS = ("ask", "research", "build", "review", "learn")
FENCE = re.compile(r"^```text\n(.+?)\n```$", re.M | re.S)


def load_cards(zh=False):
    suffix = ".zh-CN.md" if zh else ".md"
    cards = {}
    for chapter in CHAPTERS:
        source = (PROMPTS / (chapter + suffix)).read_text(encoding="utf-8")
        for section in source.split('\n<a id="p')[1:]:
            anchor, body = section.split('"></a>\n\n', 1)
            heading, rest = body.split("\n", 1)
            label, title = heading.removeprefix("## ").split(" · ", 1)
            blocks = FENCE.findall(rest)
            if label != anchor or len(blocks) != 1 or not title.strip():
                raise ValueError(f"Malformed card {chapter}/{anchor}")
            number = int(label)
            if number in cards:
                raise ValueError(f"Duplicate prompt {label}")
            cards[number] = (title, blocks[0], chapter, rest)
    if not cards:
        raise ValueError("Empty prompt library")
    return cards


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--zh", action="store_true", help="Use Simplified Chinese")
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("number", type=int, nargs="?", help="Print a prompt by number")
    mode.add_argument("--find", metavar="TEXT", help="Search titles, examples and prompts")
    mode.add_argument("--check", action="store_true", help="Validate both collections")
    args = cli.parse_args()
    cards = load_cards(args.zh)
    if args.check:
        other = load_cards(not args.zh)
        if list(cards) != list(range(1, len(cards) + 1)) or list(cards) != list(other):
            cli.error("Card numbers must be consecutive and match across languages")
        for number, (_, body, chapter, _) in cards.items():
            if chapter != other[number][2] or not body.strip() or not other[number][1].strip():
                cli.error(f"Check card {number}")
        print(f"OK · {len(cards)} pairs")
        return 0
    if args.number is not None:
        if args.number not in cards:
            cli.error("找不到这个编号" if args.zh else "Unknown prompt number")
        print(cards[args.number][1])
        return 0
    needle = (args.find or "").casefold()
    found = False
    for number, (title, _, chapter, text) in cards.items():
        if needle in f"{title}\n{chapter}\n{text}".casefold():
            found = True
            print(f"{number:02d}  {title}")
    if not found:
        print("未找到匹配项" if args.zh else "No matches", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
