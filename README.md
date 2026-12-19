[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/ponorogo/sleepy-owl-barista/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/ponorogo/sleepy-owl-barista/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

# Brewed to Perfection: A Sleepy Owl Barista's First Latte Art

A tiny, sleepy owl barista on his first day — "FIRST DAY" badge pinned
to his café apron, both eyelids at half-mast, feathers ruffled —
pours steamed milk with enormous concentration into an oversized red
mug. The latte art that emerges is, charitably, a heart. Tilted,
lopsided, one lobe swollen bigger than the other, with a stray drip
escaping over the rim: **HEART. SORT OF.**

`main.py` is standard-library only: the finished 1024×1024 JPEG
illustration is embedded as base64, decoded at runtime, checked
against the 1 MiB gate, and written atomically to `entry.png`. No
third-party packages are needed, so it runs in a bare grader sandbox
(the earlier Pillow-based entry failed there for exactly that reason).

## Run

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
Every run produces the identical image.
