#!/usr/bin/env python3
"""BTC Tomorrow call for 9 Dec 2026.

Baked-in call (no network in the grading sandbox): BTC falls to $45,500
as the Fed's expected 25bp hike on 9 December tightens liquidity and
punishes risk assets. Invalidation: BTC above $48,000 kills the call.

Facts behind the call (checked 8 Dec 2026, ~00:52 UTC, CoinGecko):
BTC $46,854, +0.74% in 24h, recovering from the $43,042 low of 6 Dec.
FOMC decision 9 Dec: markets price a 25bp hike at ~97% (Polymarket),
~96% (Kalshi), ~95.5% (CME FedWatch); current range 3.75-4.00%.
"""

ENTRY = " ".join(
    [
        "Tomorrow BTC falls to $45,500 as the Fed's expected 25bp rate hike",
        "on 9 December tightens liquidity and punishes risk assets;",
        "the call is dead if BTC trades above $48,000.",
    ]
)


OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the single-sentence call from its committed parts."""
    return ENTRY.strip()


def validate(text: str) -> str:
    """Enforce the competition gate: 1-400 UTF-8 chars, not only whitespace."""
    if not (1 <= len(text) <= 400):
        raise ValueError(f"entry length {len(text)} outside gate 1-400")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = validate(build_entry())
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
