# The Daily Ledger — Numbers Edition

[![make.fun](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b20-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b20-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image that sums up the world's news of **Wednesday, 25 November 2026** — told in
numbers. 50 stories across 10 regions, led by three heroes, each with its big figure
up front and a full figures table for the other 47 stories.

## The day in three numbers

| Hero | Figure | Story |
|------|--------|-------|
| 1 — Global trade | **20%** | Trump proposes new tariffs on 14 trading partners; China faces 20%, the EU 15%, Vietnam 20%. |
| 2 — East Asia markets | **-6.16%** | AI chip selloff crashes the Kospi to 4,697.51; Samsung -9.87%, SK Hynix -11.05%. |
| 3 — East Asia space | **1ST** | Shenzhou-24 carries Muhammad Zeeshan Ali, the first foreign astronaut aboard China's Tiangong station. |

Every card carries a certainty letter: **C** = confirmed, **R** = reported,
**CL** = claim from a single source (Hormuz tanker strikes, Houthi refinery-fire claim).

## Also inside (47 more figures)

Houthi drones downed over Ras Tanura (4), Gaza security chief killed (4), Cairo tanker
fire (31 dead), Cartagena hostages freed (76), Bogor gold mine (9 dead, 17 trapped),
Australia–Solomon Islands treaty ($740M), Iowa lead-azide blast (9,500 lbs), Nvidia
downgrade watch (-3.9%), the 100th Macy's parade postponed, Abrego Garcia in Madrid,
US Q3 GDP (+4.3%), Brent (+3.5% to $94.81), and 35 more — including the tariff table
(EU 15%, India 17%, the 18% group, Singapore 10%) and the full Kospi rout.

## How it is built

- `gen.py` renders `entry.png` (1024x640, Pillow, build time only).
- `main.py` is **standard library only** — it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies size, dimensions and checksum.
- The grader runs with no network and no third-party packages, so `main.py`
  imports nothing beyond the standard library.

## Run it

```sh
python3 gen.py            # render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy to out/entry.png
```

Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.
All figures as reported on Wednesday 25 November 2026.

## License

MIT — see [LICENSE](LICENSE).
