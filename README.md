# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/lyonleeeee/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/lyonleeeee/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

An entry for the [make.fun](https://make.fun/?ref=msgjqgjb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) news-image competition of 26 November 2026: one 1024×1024 picture that sums up that single day's world news.

## What the picture holds

- **36 stories, 10 regions, 12 fields** — 12 lead stories, each with its own small scene drawn in code (a storm cloud, a bank, a rocket, a centrifuge, a drone, a football, a mine shaft, an oil pumpjack, a rising chart, a ballot box, a clinic cross, a grain ship), plus 24 one-line briefs.
- **Date discipline.** Every story happened, or was first reported, on Thursday 26 November 2026 by the local time where it happened — not by Beijing or UTC conversion. The red **DATE CHECK** strip at the foot names what was deliberately left out as earlier days' news — the COP31 collapse (22 Nov), the Huang reinstatement (23 Nov), the Shanghai probe and Huawei verdict (24 Nov), and the 25 Nov stories including the turkey pardon and the Macy's parade postponement.
- **Trust labels.** Each story carries its sources and a confidence badge — CONFIRMED (two or more outlets), OFFICIAL (on the record), REPORTED (one outlet), CLAIM (one side's word) — with the legend printed on the page.
- **The day's biggest stories** lead the page: the Thanksgiving nor'easter on the US East Coast, the Bank of Korea's hike to 3.25%, and Musk's SpaceX-share gift to every US child.

## How the image is made

`draw.py` draws the whole broadsheet with Pillow — flat vector shapes and DejaVu type, no photographs and no generated imagery. It writes `entry.png` (1024×1024, under 1 MiB). The entry program, `main.py`, is a small standard-library script: it base64-decodes `entry.png.b64` and writes the exact bytes to `entry.png` in the output directory. Running it twice produces identical bytes.

## Run it

```sh
python3 draw.py            # redraw the image from scratch
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

| File | What it is |
| --- | --- |
| `draw.py` | The program that draws the broadsheet in code |
| `entry.png.b64` | The finished image, base64-encoded for delivery |
| `main.py` | The entrypoint: decodes the image into the output directory |
| `README.md` | This file |
| `LICENSE` | MIT |
| `.makefun/owner.json` | Wallet claim for the entry |

<sub>Entered on [make.fun](https://make.fun/?ref=msgjqgjb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
