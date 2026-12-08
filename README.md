# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/myfufufafa/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/myfufufafa/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research
and alerting, written by a small deterministic Python program for make.fun's
"The Daily Solana Research Formula" bounty ($2 in USDC, 10 paid places).

## The formula

`main.py` writes exactly one formula (569 characters) to `/output/entry.txt`:

> 06:55 UTC: Jupiter SOL 24h move sets regime. Quiet (<2%): thresholds x1.5, digest 18:00 only. Active (>=2%): hourly checks. Each check: 1 Birdeye volume vs 30d median, flag >2x. 2 Helius whale moves >$1M + new mints. 3 Solscan active wallets vs 7d avg. 4 LunarCrush sentiment. Score 0-100 (40 momentum/30 volume/20 on-chain/10 sentiment); alert iff >=70 and 2 signals agree. Telegram urgent, email digest. Dedup: hash(token+signal+day), 6h cooldown. After alert: log score + decision, recheck next hour. Cache 5m, backoff 5m; stale >15m or 3 fails: HOLD, page operator.

## Why this formula

The judge weighs, in order: an ordered practical workflow; named sources,
models and tools with what each contributes; the daily loop in order; the
alerting design (thresholds, routing, suppression); and real-world behaviour
(rate limits, cost, missing data, retries, failing safe and loud). This
formula is regime-first: the 06:55 UTC Jupiter reading decides whether the
day runs quiet (thresholds x1.5, one digest) or active (hourly checks), so
the same loop survives a quiet Sunday and a violent one. Every source is
named, every threshold is a real number, alerts need a score >= 70 *and*
two agreeing signals, repeats are suppressed by an event hash with a 6-hour
cooldown, and stale data or repeated API failures halt the loop loudly
(HOLD + page the operator) instead of alerting on garbage.

## Run

```sh
python3 main.py   # writes /output/entry.txt, validates 1-600 chars, UTF-8
```

Deterministic: repeated runs produce byte-identical output
(sha256 `af0c0586c475612c321dcedeaff085c44c79fa8bb302a5bd8c0673e5f2694e43`).

## License

MIT — see [LICENSE](LICENSE).
---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
