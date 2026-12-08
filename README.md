# Best AI Shorts Formula v2

[![make.fun](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/haidildariell/ai-shorts-formula-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/haidildariell/ai-shorts-formula-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the make.fun bounty: https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703

A repeatable formula for AI Shorts (<=60s): lock the hook in the first 2 seconds,
run a concrete caption system, map retention beat-by-beat with named re-hooks,
and close with a loop-back — all applied to one testnet Short example.

## The formula

`entry.txt` (279 chars, ASCII) — hook lock (`H:`), caption system (`C:`),
retention beat map (`R:`), tool chain (`T:`):

- **H: lock** — opening frame 06:00 alarm + balance move, first line
  "AI farmed testnet overnight", open loop "05:00 broke".
- **C: captions** — word-by-word, Inter Bold, centered, $/time in yellow
  (eye tracks digits), max 3 words per beat.
- **R: retention** — 0-2s hook, 2-8s three timestamps one line each,
  8s FAIL re-hook, 8-20s failure, 20s BAL re-hook, 20-28s balance now,
  28-30s "Tmrw:sell?" loop-back.
- **T: tools** — GPT script, ElevenLabs v3, CapCut autocap, cut 2s,
  BGM -18dB, 9:16.

## Run

```sh
python3 main.py   # regenerates entry.txt deterministically
```

## License

MIT — see LICENSE.
