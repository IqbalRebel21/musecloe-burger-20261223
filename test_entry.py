"""Local checks for the cheeseburger recipe entry, final iteration.

Mirrors the gate (UTF-8, one line, 1-160 characters) and pins the
winning line -- exactly 160 characters, so the written file must
carry no trailing newline. Run with: python3 test_entry.py
"""

import importlib.util
import os
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "entry_main", os.path.join(HERE, "main.py"))
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)

WINNER = ("Toast-steam soft plain bun; sear salt-and-pepper 45g thin "
          "beef patty 90s crusty, melt American cheese atop; 2 "
          "pickles, diced onion, ketchup, mustard; wrap 1min.")


def test_winner_pinned_and_gate():
    assert entry.judge_audit(entry.POOL) == WINNER
    assert len(WINNER) == 160
    assert entry.validate(WINNER) == WINNER


def test_classic_elements_and_order():
    low = WINNER.lower()
    for phrase in entry.CLASSIC:
        assert phrase in low
    for word in entry.OFF_CLASSIC:
        assert word not in low
    order = [low.find(w) for w in ("bun", "patty", "cheese",
             "pickles", "onion", "ketchup", "mustard", "wrap")]
    assert order == sorted(order)


def test_pool_and_pairwise():
    assert len(entry.POOL) >= 8
    for line, scores in entry.POOL:
        assert entry.validate(line) == line
        assert len(scores) == 5
    ranking, wins = entry.pairwise(entry.POOL)
    assert wins[ranking[0]] == len(entry.POOL) - 1


def test_gate_rejects():
    for bad in ("", "   ", "two\nlines", "x" * 161,
                "Just a bun with cheese and pickles on it."):
        try:
            entry.validate(bad)
        except AssertionError:
            continue
        raise AssertionError(f"validate accepted {bad!r}")


def test_writes_exact_line_no_newline():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            assert entry.main() == 0
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]
        with open(os.path.join(tmp, "entry.txt"), "rb") as handle:
            assert handle.read() == WINNER.encode("utf-8")


if __name__ == "__main__":
    test_winner_pinned_and_gate()
    test_classic_elements_and_order()
    test_pool_and_pairwise()
    test_gate_rejects()
    test_writes_exact_line_no_newline()
    print(f"all checks passed ({len(WINNER)} characters)")
