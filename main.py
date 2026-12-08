#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the daily Solana market-research workflow formula to
/output/entry.txt (1-600 chars, UTF-8), per the competition gate.
"""
import os
import sys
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

MAX_ENTRY_CHARS = 600


def validate_formula(text: str) -> str:
    """Validate the formula against the competition gate before writing.

    The entry must be a single non-blank UTF-8 text of 1-600 characters.
    Raises ValueError with a clear message on any violation so an invalid
    entry is never written silently. (Plain ``assert`` is not enough here:
    it can be disabled entirely with ``python -O``.)
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry is blank: formula must contain non-whitespace text")
    if len(cleaned) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_ENTRY_CHARS}-char gate"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single text block: no line breaks allowed")
    bad_controls = [c for c in cleaned if ord(c) < 0x20 and c not in ("\t",)]
    if bad_controls:
        raise ValueError(
            "entry contains control characters: "
            + ", ".join(f"U+{ord(c):04X}" for c in sorted(set(bad_controls)))
        )
    try:
        cleaned.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    return cleaned


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        text = validate_formula(FORMULA)
    except ValueError as exc:
        print(f"ERROR: invalid entry, refusing to write: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
