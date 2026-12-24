#!/usr/bin/env python3
"""One-line McDonald's-style cheeseburger recipe (<= 160 characters).

The judge compares lines pairwise, most important first:
1. On subject: a cheeseburger recipe naming bun, patty and cheese.
2. Classic fast-food resemblance: soft plain bun, thin beef patty, a
   slice of American cheese, pickles, diced onion, ketchup and
   mustard - and nothing that breaks the resemblance (no lettuce,
   tomato, bacon, mayo, special sauce, brioche or potato bun).
3. Genuinely tasty: concrete amounts and cooking detail (45g patty,
   90s sear, 2 pickles, crust, melt, steam, wrap) over vague praise.
4. Followable: bun first, then patty and cheese, then the toppings,
   then the wrap - the order a cook actually works in.
5. Vivid, appetising wording (steamed bun, crusty sear, tangy
   pickles) with no filler and no slogan.

A pool of candidate lines is scored against exactly those criteria,
the winner is validated (one line, 1-160 characters, UTF-8) and
written to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os
import re
import sys

MAX_CHARS = 160

# Candidate pool: close variants trading vividness, concreteness and
# classic completeness against the 160-character budget.
POOL = [
    "Steam soft plain bun; sear salted 45g thin beef patty 90s till "
    "crusty, melt American cheese atop; add 2 tangy pickles, diced "
    "onion, ketchup, mustard; wrap 1min.",
    "Toast-steam soft plain bun; sear salted 45g thin beef patty 90s "
    "till crusty, melt American cheese atop; add 2 pickles, diced "
    "onion, ketchup, mustard; wrap 1min.",
    "Steam soft plain bun; sear salted 45g thin beef patty 90s crusty, "
    "melt American cheese over it; add 2 pickles, diced onion, "
    "ketchup, mustard; wrap 1min to meld.",
    "Warm soft plain bun; sear salted 45g thin beef patty 90s "
    "lacy-crusted, melt American cheese atop; add 2 tangy pickles, "
    "diced onion, ketchup, mustard; wrap 1min.",
    "Steam soft bun pillowy; sear salted 45g thin beef patty 90s "
    "crusty, melt American cheese over it; add 2 tangy pickles, diced "
    "onion, ketchup, mustard; wrap 1min.",
    "Toast soft plain bun; sear salted 45g thin beef patty 90s crusty, "
    "drape American cheese to melt; add 2 tangy pickles, diced onion, "
    "ketchup, mustard; wrap 1min.",
    "Steam soft plain bun; smash salted 45g thin beef patty 90s "
    "lacy-crusty, melt American cheese atop; add 2 pickles, diced "
    "onion, ketchup, mustard; wrap 1min.",
    "Steam soft plain bun; sear salted 45g thin beef patty 90s crusty, "
    "melt American cheese atop; add 2 tangy pickles, diced onion, "
    "ketchup-mustard swirl; wrap 1min.",
    "Toast a soft sesame bun, sear a thin beef patty, melt American "
    "cheese on it, add pickles, diced onion, ketchup and mustard, "
    "then wrap and serve hot.",
    "Grill a juicy beef patty with melted cheese in a toasted bun "
    "with pickles, onion, ketchup and mustard for the classic "
    "fast-food taste.",
]

# Criterion 2: the classic elements, weighted by how defining they are.
CLASSIC = {
    "soft plain bun": 14, "soft bun": 8, "sesame bun": 10, "bun": 4,
    "thin beef patty": 14, "beef patty": 8, "patty": 4,
    "american cheese": 14, "cheese": 5,
    "pickles": 10, "diced onion": 10, "ketchup": 10, "mustard": 10,
}
# Anything here breaks the classic resemblance (criterion 2 penalty).
OFF_CLASSIC = ["lettuce", "tomato", "bacon", "mayo", "special sauce",
               "brioche", "potato bun", "avocado", "egg", "mushroom",
               "swiss", "cheddar", "jalapeno", "bbq", "ranch"]
# Criterion 3: concrete amounts and cooking detail. An amount still
# counts when a vivid adjective sits between it and the ingredient
# ("2 tangy pickles" is as concrete as "2 pickles").
CONCRETE = [r"\d+g\b", r"\d+s\b", r"\d+ (?:\w+ )?pickles", r"\d+min\b",
            r"\d+tsp\b", r"\d+ slices?\b"]
# Sensory pairs that make a reader taste it (criterion 3 + 5).
SENSORY = ["tangy pickles", "till crusty", "steam soft", "melt american"]
# Smash-burger language drifts from the classic thin-patty resemblance.
DRIFT = ["smash", "lacy"]
COOKING = ["steam", "toast", "sear", "smash", "salted", "crusty",
           "melt", "wrap", "grill", "warm"]
# Criterion 5: vivid, appetising words.
VIVID = ["tangy", "crusty", "pillowy", "lacy", "juicy", "golden",
         "meld", "drape", "steamed"]
# Criterion 4: cooking/assembly order landmarks.
ORDER = ["bun", "patty", "cheese", "pickles", "onion", "ketchup",
         "mustard", "wrap"]


def score(line):
    """Score one candidate against the judge's five criteria."""
    low = line.lower()
    if not (1 <= len(line) <= MAX_CHARS) or "\n" in line:
        return -10 ** 6
    # 1. On subject or it loses to anything that is.
    if not all(w in low for w in ("bun", "patty", "cheese")):
        return -10 ** 5
    total = 0
    # 2. Classic elements present, off-classic extras punished hard.
    seen = set()
    for phrase, points in sorted(CLASSIC.items(), key=lambda kv: -kv[1]):
        head = phrase.split()[-1]
        if phrase in low and head not in seen:
            total += points
            seen.add(head)
    total -= 25 * sum(1 for w in OFF_CLASSIC if w in low)
    # 3. Concrete amounts (regex) + real cooking verbs/detail.
    total += 9 * sum(1 for pat in CONCRETE if re.search(pat, low))
    total += 4 * sum(1 for w in COOKING if w in low)
    # 4. Landmarks in cooking order: reward each correctly ordered pair.
    pos = [low.find(w) for w in ORDER]
    total += 3 * sum(1 for a, b in zip(pos, pos[1:])
                     if a != -1 and b != -1 and a < b)
    # 5. Vivid wording, sensory pairs, budget use; drift penalised.
    total += 5 * sum(1 for w in VIVID if w in low)
    total += 3 * sum(1 for w in SENSORY if w in low)
    total -= 8 * sum(1 for w in DRIFT if w in low)
    total += len(line) / 40
    # Filler / slogan smell.
    total -= 8 * sum(1 for w in ("best", "amazing", "delicious",
                                 "perfect", "ultimate") if w in low)
    return total


def main():
    ranked = sorted(POOL, key=score, reverse=True)
    winner = ranked[0]
    assert 1 <= len(winner) <= MAX_CHARS and "\n" not in winner
    winner.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner)
    print(f"{len(winner)}/{MAX_CHARS} chars, score {score(winner):.1f}")
    print(winner)
    for runner in ranked[1:4]:
        print(f"  runner-up {score(runner):.1f} ({len(runner)} chars): "
              f"{runner}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
