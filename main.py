#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A practical AI workflow formula for automating daily Solana market research
and alerting. Running this program writes the formula (569 characters) to
/output/entry.txt. Standard library only; fully deterministic.
"""

import os

FORMULA = (
    "06:55 UTC: Jupiter SOL 24h move sets regime. "
    "Quiet (<2%): thresholds x1.5, digest 18:00 only. "
    "Active (>=2%): hourly checks. "
    "Each check: 1 Birdeye volume vs 30d median, flag >2x. "
    "2 Helius whale moves >$1M + new mints. "
    "3 Solscan active wallets vs 7d avg. "
    "4 LunarCrush sentiment. "
    "Score 0-100 (40 momentum/30 volume/20 on-chain/10 sentiment); "
    "alert iff >=70 and 2 signals agree. "
    "Telegram urgent, email digest. "
    "Dedup: hash(token+signal+day), 6h cooldown. "
    "After alert: log score + decision, recheck next hour. "
    "Cache 5m, backoff 5m; stale >15m or 3 fails: HOLD, page operator."
)

# Sealed gate: entry.txt must be UTF-8 text of 1 to 600 characters.
assert 1 <= len(FORMULA) <= 600, f"formula is {len(FORMULA)} chars, gate is 1-600"
assert FORMULA.strip(), "formula must not be only whitespace"


def _validate(text: str) -> None:
    """Guard: the formula must name its sources, a threshold, and a fail-safe."""
    for required in ("Jupiter", "Birdeye", "Helius", "Solscan", "LunarCrush",
                     ">=70", "HOLD"):
        assert required in text, f"formula is missing required element: {required}"


def main() -> None:
    _validate(FORMULA)
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
