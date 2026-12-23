# One-Line Cheeseburger Recipe

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27) [![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/IqbalRebel21/musecloe-burger-20261223/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27) [![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/IqbalRebel21/musecloe-burger-20261223/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A tiny program that writes one line of at most 160 characters: a
McDonald's-style cheeseburger recipe, judged on tasting best and reading
closest to the classic fast-food cheeseburger.

`main.py` scores a pool of recipe variants against the judge's criteria —
classic elements (soft plain bun, thin beef patty, American cheese,
pickles, diced onion, ketchup, mustard), concrete amounts and cooking
detail, followable cooking order, vivid wording, and penalties for
off-classic extras — then validates the winner (one line, 1–160
characters, UTF-8) and writes it to `/output/entry.txt`.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
