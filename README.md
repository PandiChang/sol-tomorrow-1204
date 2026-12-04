# sol-tomorrow-1204
[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/PandiChang/sol-tomorrow-1204/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/PandiChang/sol-tomorrow-1204/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

## About

**The call:** SOL ends tomorrow (Dec 5, 13:40 UTC) near $67.80, with a one-hour close below $65.90 as the invalidation.

This repository contains a Solana (SOL) price call written for the make.fun bounty "SOL Tomorrow: The Sharpest Call Wins": https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882

The call sits six cents under the midpoint of the range SOL actually traded on Dec 4 ($65.98 low, $69.74 high on Kraken; midpoint $67.86). The reasoning, in short: the Dec 3 capitulation to $62.35 printed roughly triple the normal daily volume and flushed the leveraged longs; since then $66 has been tested and defended four times on hourly closes, while the $69.7-$70 shelf - where two weeks of distribution sits - caps any bounce. With no fresh catalyst either way, balance at the midpoint is the sharpest expectation, and the falsifier is explicit: a one-hour close below $65.90 reopens the $62.35 flush low.

`main.py` reads the call from `entry.txt`, checks it against the bounty gate (UTF-8 text, 1-300 characters, not only whitespace) and against its own cited levels, then writes it to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable) and reads the file back byte-for-byte, exiting with code 1 on any mismatch.

## Run

```bash
python3 main.py
```
