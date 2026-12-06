# btc-call-8-dec-2026

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/mizuseii/btc-call-8-dec-2026/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/mizuseii/btc-call-8-dec-2026/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Built for the [make.fun](https://make.fun) Bitcoin price call bounty.

Entry for the [make.fun bounty "Call the Bitcoin number"](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2): one definite Bitcoin price number for 00:00 UTC on 8 December 2026, plus one sentence of reasoning.

## The call

**$45,884** — Bitcoin reclaims its $45,884 resistance as the record $4B capitulation flush exhausts sellers and buyers who defended the $42,000 low on 4 December push price back to the shelf where 5 December closed.

The reasoning: on 5 December Bitcoin capitulated in a record ~$4B flush — daily closes fell from $58,934.83 (2 Dec) to $45,028.17 (5 Dec), a ~27.5% weekly drop — with the 1-day RSI at ~11, deeply oversold. Buyers defended the $42,000 low on 4 December and the session pushed to a $45,937.50 high on 5 December. With sellers exhausted by the flush, the post-capitulation mean-reversion bounce over the ~47 hours to 00:00 UTC on 8 December carries price back to the nearest meaningful resistance, $45,884 — the shelf where 5 December closed.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=<out> python3 main.py
```

It writes one file, `<out>/entry.txt`, holding exactly the call above — no trailing newline, UTF-8, 242 characters. Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, the path the make.fun program/v1 harness expects.

Only the Python standard library is used, and the output is fully deterministic: the same program always writes the same bytes.

## License

MIT — see [LICENSE](LICENSE).
