#!/usr/bin/env python3
"""Entry for make.fun bounty "Call the Bitcoin number".

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning
naming a specific causal driver. Deterministic, standard library only.
"""

import os

ENTRY = (
    "$45,884 at 00:00 UTC on 8 December 2026: Bitcoin reclaims its $45,884 "
    "resistance as the record $4B capitulation flush exhausts sellers and "
    "buyers who defended the $42,000 low on 4 December push price back to "
    "the shelf where 5 December closed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
