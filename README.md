# The Card Catalogue — one day, 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/aslfahim/newsimg04-usopselaluhoki/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/aslfahim/newsimg04-usopselaluhoki/reward.svg)](https://make.fun/c/news-image-20261204)

Sum up 4 December's world news in one image: a wooden library card-catalogue cabinet whose 40 catalogue cards file Friday 4 December 2026's world news by continent — Europe, the Americas, the Middle East, Asia, Africa and the wider world — each card with a call number, a subject heading and a typed summary line, stamped "DUE DATE · 4 DEC 2026".

## Run

```sh
python3 gen_image.py   # renders entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is standard library only: it verifies the PNG header and dimensions, then copies the pre-rendered `entry.png` into `$MAKEFUN_OUTPUT_DIR`. The image itself is drawn by `gen_image.py` (Pillow), which the grader never executes.

## Entry

- Competition: [news-image-20261204 — Sum up 4 December's world news in one image](https://make.fun/c/news-image-20261204)
- 40 stories, 6 continents, every story reported on Friday 4 December 2026.
