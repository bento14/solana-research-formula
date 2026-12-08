#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the daily Solana market-research workflow formula to
/output/entry.txt (1-600 chars, UTF-8), per the competition gate.
"""
import os
from pathlib import Path

FORMULA = (
    "06:55 UTC daily: 1) CoinGecko Pro + Birdeye fetch SOL price, 24h vol, "
    "top DEX pairs; Helius streams wallet/token flows; Santiment scores "
    "sentiment. 2) Compute 24h return, vol vs 7d avg, Binance funding, "
    "whale net flow. 3) Act only if 2+ fire: |return|>5%, vol>2x avg, "
    "whale flow>$1M, sentiment z>2. 4) Alert via Telegram bot: HIGH=2 "
    "signals, CRITICAL=3; dedup (token,signal) 4h in Redis; quiet "
    "02:00-06:00 UTC except CRITICAL. 5) Retry 3x backoff, 429 pauses 60s; "
    "stale data >15min skipped+logged, 3rd failure pages on-call; $5/day "
    "cap via caching; Sundays run same loop, thresholds x1.5."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text.strip(), "entry must not be only whitespace"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
