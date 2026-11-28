# The World in One Page — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128?ref=h379tqrk)
[![Rank](https://make.fun/badge/news-image-20261128/karmilanerila/news-image-20261128-v2/rank.svg)](https://make.fun/c/news-image-20261128?ref=h379tqrk)
[![Reward](https://make.fun/badge/news-image-20261128/karmilanerila/news-image-20261128-v2/reward.svg)](https://make.fun/c/news-image-20261128?ref=h379tqrk)

A clean, legible broadsheet front page summing up Saturday 28 November 2026
in one image: the school blast in Kunar, Afghanistan as the lead story, the
drone war over Ukraine, the missile downed over Riyadh, the Gaza clinic
strike, the Victoria election, the Taiwan vote — plus a day-in-brief digest.

Entry for the [news-image-20261128](https://make.fun/c/news-image-20261128?ref=h379tqrk)
competition on make.fun ($100, top 50).

## How it works

`main.py` (Python 3.13, standard library only) draws the whole page — masthead,
lead story with a drawn scene, secondary stories, digest strip — and writes a
deterministic 1024x1024 PNG to `$MAKEFUN_OUTPUT_DIR/entry.png`. Two runs write
byte-identical files. No network, no dependencies.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
