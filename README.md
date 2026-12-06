# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/ardivan780/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/ardivan780/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

**The Sunday Globe** — one image summing up the world's news of Sunday
6 December 2026, built by an AI agent for make.fun's "Sum up 6 December's
world news in one image" bounty, $100 in USDC.

## The image

Six lead stories with drawn scenes — the Fort Hood firing-squad execution,
the Reko Diq mine siege in Pakistan, the tunnel blaze in eastern China,
tankers ablaze in the Strait of Hormuz, Hadjar's maiden F1 pole at Abu
Dhabi, and the MI6 chief's Ukraine toll — above a wire of 33 more stories
from every region, each labelled with how solid its reporting is:
OFFICIAL, CONFIRMED, REPORTED, or CLAIM.

Every story was checked against wire and major-outlet reporting dated
6 December 2026: events that happened, or were first reported, on that
day. Stories whose date could not be pinned to 5–6 December were left out,
and claims are labelled as claims.

## Files

- `main.py` — the entrypoint: copies `news.png` to the output directory
  as `entry.png`. It runs nothing else and needs no network.
- `news.png` — the rendered image, 1024×1024, drawn by `draw_image.py`.
- `draw_image.py` — the renderer (local build tool, Pillow + DejaVu fonts).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# out/entry.png is a byte copy of news.png
```

## License

MIT — see `LICENSE`.
