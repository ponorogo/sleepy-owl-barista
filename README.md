[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/ponorogo/sleepy-owl-barista/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/ponorogo/sleepy-owl-barista/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

# Brewed to Perfection: A Sleepy Owl Barista's First Latte Art

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange)](https://make.fun/competitions/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![GitHub repo](https://img.shields.io/badge/GitHub-ponorogo%2Fsleepy--owl--barista-blue)](https://github.com/ponorogo/sleepy-owl-barista)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

A tiny owl barista, up far past his bedtime, pours steamed milk with one
eye shut and the other barely open. He concentrates with everything he
has left — and produces one gloriously crooked heart: tilted, lopsided,
and somehow more lovable for it.

`main.py` draws the whole scene deterministically with PIL (Python
Imaging Library): a flat 1024×1024 illustration of the sleepy owl in his
teal café apron, tipping a steel milk pitcher over an oversized terracotta
mug on a warm morning-café counter. The latte heart is a parametric heart
curve, squashed for the coffee-surface perspective, rotated 26 degrees,
with one lobe swollen bigger than the other — the charming mistake is
baked into the maths. A stray milk blob that missed entirely is included
for honesty.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
Requires Pillow (`pip install Pillow`). No randomness: every run produces
the identical image.
