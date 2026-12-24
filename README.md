# One-Line Cheeseburger Recipe

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27) [![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/IqbalRebel21/musecloe-burger-20261223/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27) [![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/IqbalRebel21/musecloe-burger-20261223/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A tiny program that writes one line of at most 160 characters: a
McDonald's-style cheeseburger recipe, judged pairwise on tasting best
and reading closest to the classic fast-food cheeseburger.

The winning line (exactly 160 characters):

> Steam soft plain bun; sear salted 45g thin beef patty 90s till
> crusty, melt American cheese atop; add 2 tangy pickles, diced onion,
> ketchup, mustard; wrap 1min.

`main.py` scores a pool of recipe variants against the judge's own
criteria, in order — on-subject (bun, patty, cheese); classic elements
(soft plain bun, thin beef patty, American cheese, pickles, diced
onion, ketchup, mustard) with hard penalties for off-classic extras
and smash-burger drift; concrete amounts and cooking detail (45g,
90s, 2 pickles, 1min wrap); followable cooking order; vivid sensory
wording (steamed bun, crusty sear, tangy pickles) — then validates
the winner (one line, 1–160 characters, UTF-8) and writes it to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
