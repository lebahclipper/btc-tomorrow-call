[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![make.fun · Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/lebahclipper/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard)
[![make.fun · Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/lebahclipper/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow Call — 9 December 2026

Entry for the [make.fun](https://make.fun) bounty **"BTC Tomorrow: Sharpest Price Call Wins"** — a program that writes one sharp, committed BTC price call for tomorrow (9 Dec 2026) to `/output/entry.txt`.

## The call

> Tomorrow BTC falls to $45,500 as the Fed's expected 25bp rate hike on 9 December tightens liquidity and punishes risk assets; the call is dead if BTC trades above $48,000.

- **Direction / target:** bearish — BTC falls to **$45,500** (from $46,854 at entry time)
- **Catalyst:** the FOMC rate decision on **9 December 2026** — markets price a 25bp hike at ~97% (Polymarket), ~96% (Kalshi), ~95.5% (CME FedWatch); the hike tightens liquidity and pressures risk assets
- **Invalidation:** the call is dead if BTC trades above **$48,000**
- **Length:** 171 characters (gate: 1–400), one sentence, one coherent thesis

## Why this call

BTC was $46,854 at ~00:52 UTC on 8 Dec 2026 (+0.74% in 24h, CoinGecko), recovering from the $43,042 low of 6 Dec. The single sharpest named event inside the next 24 hours is the FOMC decision on 9 December: the hike is the overwhelming market consensus, so a hawkish decision (and Powell's press conference) is the most realistic near-term driver of a risk-off leg down in BTC. The target ($45,500) sits between the current price and the recent low; the invalidation ($48,000) sits above the recovery range, so the call is checkable and falsifiable.

## How it works

`main.py` (Python 3.13) needs no network — the grading sandbox has none, so the call is baked in as a constant. It assembles the entry from its committed parts, validates it against the competition gate (1–400 UTF-8 characters, not only whitespace), and writes it to `/output/entry.txt`. Two runs produce byte-identical output.

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun wallet claim
