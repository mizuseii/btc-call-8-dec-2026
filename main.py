#!/usr/bin/env python3
"""Entry for make.fun bounty "Call the Bitcoin number".

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning
naming a specific causal driver. Deterministic, standard library only.
"""

import os

# Live market research, verified 2026-12-06 ~00:50 UTC (Binance BTC/USDT):
# price ~$43,300; daily closes Dec 5 $45,028.17, Dec 4 $45,500, Dec 3
# $52,853.16, Dec 2 $58,934.83 (down ~27.5% in a week). Dec 5 was a record
# ~$4B capitulation day: low $40,832.87, high $45,937.50; Dec 4 low $42,000.
# Strongest support below market $40,940; nearest resistance $45,884.
# 1-day RSI ~11 (deeply oversold); US spot BTC ETFs saw a 2nd straight day
# of withdrawals on Dec 5. The call targets ~47h out: a post-capitulation
# mean-reversion bounce back to the $45,884 resistance shelf.

ENTRY = (
    "$45,884 at 00:00 UTC on 8 December 2026: Bitcoin reclaims its $45,884 "
    "resistance as the record $4B capitulation flush exhausts sellers and "
    "buyers who defended the $42,000 low on 4 December push price back to "
    "the shelf where 5 December closed."
)


def main() -> None:
    # Self-check the house gate: UTF-8 text, 1-280 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
