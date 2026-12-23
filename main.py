#!/usr/bin/env python3
"""One-line McDonald's-style cheeseburger recipe (<=160 chars).

Judge criteria, most important first:
1. On subject: bun + patty + cheese named.
2. Classic fast-food: soft plain/sesame bun, thin beef patty, American
   cheese, pickles, diced onion, ketchup, mustard; nothing off-classic
   (no lettuce/tomato/bacon/mayo/special sauce/brioche/potato bun).
3. Tasty + concrete: amounts (45g, 2 pickles), cooking detail
   (sear time, crust, cheese melt, steam, wrap-meld).
4. Followable: ingredients in cooking/assembly order.
5. Vivid appetising words, no filler/slogan.

A pool of variants is scored against those criteria; the winner is
validated (1-160 chars, one line, UTF-8) and written to entry.txt.
"""
import os
import re
import sys

MAX_CHARS = 160

POOL = [
    # Champion candidate: every classic element, amounts, toast+steam
    # bun, salted sear with crust, cheese melt, wrap-meld, in order.
    "Toast-steam soft plain bun; sear salted 45g thin beef patty 90s till crusty, melt American cheese atop; add 2 pickles, diced onion, ketchup, mustard; wrap 1min.",
    # Same skeleton, tangy pickles instead of toast-steam.
    "Steam soft plain bun; sear salted 45g thin beef patty 90s till crusty, melt American cheese atop; add 2 tangy pickles, diced onion, ketchup, mustard; wrap 1min.",
    # Toast only, juicy patty.
    "Toast soft plain bun; sear salted 45g thin beef patty till juicy and crusty, melt American cheese atop; add 2 pickles, diced onion, ketchup, mustard; wrap 1min.",
    # Griddle temperature detail, no wrap.
    "Sear salted 45g thin beef patty on a 220C griddle 90s, melt American cheese atop; stack in a steamed soft plain bun with 2 pickles, diced onion, ketchup, mustard.",
    # Sesame variant.
    "Toast soft sesame bun; sear salted 45g thin beef patty 90s, melt American cheese atop; add 2 pickles, diced onion, ketchup, mustard; wrap 1min and eat hot.",
    # Slice-of-cheese wording, shorter technique.
    "Steam soft plain bun; sear 45g thin beef patty, salt it, melt a slice of American cheese on top; add pickles, diced onion, ketchup, mustard; wrap 1min.",
    # Assembly-first order (less followable as cooking order).
    "Soft plain bun, ketchup, mustard, diced onion, 2 pickles, American cheese melted on a salted 45g thin beef patty seared 90s; wrap 1min, eat hot.",
    # Vague praise, few amounts (weak on criterion 3).
    "Put a tasty thin beef patty with melted American cheese, pickles, diced onion, ketchup and mustard in a soft plain bun for a classic cheeseburger.",
    # Off-classic extras break the resemblance (criterion 2 penalty).
    "Toast a brioche bun; smash a beef patty, melt American cheese, add lettuce, tomato, bacon, mayo, pickles, diced onion, ketchup, mustard.",
    # Special-sauce / potato-bun variant (off the judge's classic list).
    "Toast a potato bun; sear a thin beef patty, melt American cheese, add pickles, diced onion and special sauce; wrap 1min and eat.",
    # No amounts, no timing.
    "Steam a soft plain bun, cook a thin beef patty with salt, melt American cheese over it, add pickles, diced onion, ketchup and mustard, then wrap.",
    # Double patty drift (not the classic single).
    "Toast soft plain bun; sear two salted thin beef patties, melt American cheese between them; add 2 pickles, diced onion, ketchup, mustard; wrap 1min.",
    # Over the limit: must be rejected by validation, never chosen.
    "Toast and steam a soft plain bun until pillowy; sear a well-salted 45g thin beef patty for 90 seconds until deeply crusty, melt American cheese over it, then add two tangy pickles, finely diced onion, ketchup and mustard, wrap for one minute and eat it hot.",
]

CLASSIC = [
    ("soft", 4), ("plain bun", 6), ("thin beef patty", 8),
    ("american cheese", 8), ("pickles", 6), ("diced onion", 6),
    ("ketchup", 6), ("mustard", 6),
]
OFF_CLASSIC = [
    "lettuce", "tomato", "bacon", "mayo", "special sauce", "brioche",
    "potato bun", "avocado", "jalapeno", "bbq", "mushroom", "egg",
]
TECHNIQUE = [
    ("toast", 4), ("steam", 4), ("sear", 5), ("salt", 4),
    ("crusty", 4), ("melt", 5), ("wrap", 5), ("griddle", 3),
    ("juicy", 3), ("tangy", 3), ("pillowy", 3), ("hot", 2),
]
# Followable order: bun prep -> patty -> cheese -> toppings -> wrap.
ORDER = ["bun", "patty", "cheese", "pickles", "onion", "ketchup", "wrap"]


def score(line: str) -> int:
    low = line.lower()
    if not (1 <= len(line) <= MAX_CHARS) or "\n" in line:
        return -10_000
    s = 0
    # 1. On subject.
    for word in ("bun", "patty", "cheese"):
        s += 10 if word in low else -50
    # 2. Classic resemblance, penalise anything that breaks it.
    s += sum(pts for term, pts in CLASSIC if term in low)
    s -= 12 * sum(1 for term in OFF_CLASSIC if term in low)
    if "two" in low or "double" in low:
        s -= 6  # classic is a single thin patty
    # 3. Concrete amounts and cooking detail.
    s += 6 * len(re.findall(r"\d+\s?(?:g|s|min|c\b)", low))
    s += 4 * len(re.findall(r"\b\d+ (?:pickles|slice)", low))
    s += sum(pts for term, pts in TECHNIQUE if term in low)
    # 4. Cooking/assembly order.
    pos = [low.find(t) for t in ORDER]
    s += 3 * sum(1 for a, b in zip(pos, pos[1:]) if 0 <= a < b)
    # 5. Density: reward using the budget, punish filler.
    s += len(line) // 20
    s -= 5 * sum(1 for w in ("tasty", "delicious", "best", "amazing")
                 if w in low)
    return s


def validate(line: str) -> None:
    assert isinstance(line, str) and line.strip(), "empty entry"
    assert "\n" not in line and "\r" not in line, "not one line"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars > {MAX_CHARS}"
    line.encode("utf-8")  # must be UTF-8 encodable
    low = line.lower()
    for word in ("bun", "patty", "cheese"):
        assert word in low, f"missing {word}"


def main() -> int:
    ranked = sorted(POOL, key=score, reverse=True)
    best = ranked[0]
    validate(best)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(best)
    except OSError:
        out = "entry.txt"  # local run outside the harness sandbox
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(best)
    # Re-read and validate exactly what the judge will see.
    with open(out, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    assert written == best
    print(f"{len(written)}/{MAX_CHARS} chars, score {score(written)}")
    print(written)
    for line in ranked[1:4]:
        print(f"  runner-up {score(line)} ({len(line)} chars): {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
