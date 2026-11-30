# Fortune in One Breath

[![Rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/imusic-487/fortune-in-one-breath/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/imusic-487/fortune-in-one-breath/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

Entry for the [make.fun](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626) bounty **Fortune in One Breath**: write the one-sentence fortune a person living in 2026 would keep in a wallet.

## The fortune

> A kind word spoken slowly outlasts a thousand headlines shouted in haste.

73 characters, one sentence. In a year of screens, speed and uncertainty, the quiet word you choose still outlasts the loud news that shouts past you — generous counsel, not a scolding.

## How it works

`main.py` (Python 3.13 standard library only, no model calls) writes the fortune to `/output/entry.txt`, then re-reads it and verifies the gate: UTF-8 text, 1–80 characters, not only whitespace, a single sentence on a single line.

```sh
python3 main.py
# OK: 73 chars -> /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
