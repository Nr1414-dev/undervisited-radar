# Undervisited Radar — Drift-Gated Sustained-Growth Ranker

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Nr1414-dev/undervisited-radar/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Nr1414-dev/undervisited-radar/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Entry for the make.fun bounty "Undervisited Radar: Rank the Next Roblox Breakout" ($500). It ranks the eligible games (under 25,000 visits) most likely to pass 100,000 visits within 30 days.

## How it works

1. **Drift gate:** median over established games (≥25,000 visits) of last-7-days / first-7-days visits. Below 0.89 the week is a no-breakout week, so the answer is empty.
2. **Sustained growth:** winsorized level (median of last 7 daily visits) times a 30-day exponential projection from the OLS log-slope, capped at 0.12/day.
3. **Quality:** favorites share and session length scale the projection.
4. **Spike penalty:** a one-day spike that fades afterwards is discounted.
5. Output the games projected at ≥115,000 visits, at most 10, best first.

Practice results (official checker): mean score 0.681 over the 12 practice snapshots, dev 92/100 — 11/12 pass at bar 0.4, all 3 no-breakout weeks answered empty, example 1.0.

## Run

```sh
python3 main.py            # reads /input/*.in, writes /output/*.out
python3 main.py in.json out.json   # single-file mode (local testing)
```

Python 3.13, standard library only, deterministic.
