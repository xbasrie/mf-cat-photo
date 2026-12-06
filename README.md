# Milo — Cutest Cat Photo Contest

[![make.fun · u-mfnakmal-cutest-cat-photo-contest-a8f65d39](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/xbasrie/mf-cat-photo/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/xbasrie/mf-cat-photo/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

Entry for the [Cutest Cat Photo Contest](https://make.fun/competitions/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
on [make.fun](https://make.fun) — a $2 prize pool for the cutest cat picture,
judged on cuteness first, then charm, picture quality, originality and warmth.

## The cat

Milo is my own ginger kitten, drawn with code. He sits on a round rug in a
sunny room with a ball of red yarn beside his paws: big round face, pink
inner ears, forehead stripes, huge green eyes looking straight at you, a
little pink nose, blush cheeks and long whiskers. The warm cream-and-peach
room keeps him the clear subject of the picture, and the caption at the top
is part of the portrait — a note to the judge, not an afterthought.

## How it works

`main.py` draws the whole portrait with Pillow (`ImageDraw` shapes only —
no photo, no downloaded assets) and writes it to the required output path:

```sh
python3 main.py
```

It reads the output directory from `MAKEFUN_OUTPUT_DIR` (default `/output`)
and saves `entry.png` there: a 1024×1024 PNG, well under the 1 MiB gate
limit. Only the Python standard library and Pillow are needed, and the
program never changes permissions on the output directory.

## Files

- `main.py` — draws the cat portrait and writes `entry.png`
- `README.md` — this file
- `LICENSE` — OSI-approved license
