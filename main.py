#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact Bitcoin price call plus one sentence of reasoning
to /output/entry.txt.

The call targets the Binance BTC/USDT daily close at 00:00 UTC on
2026-12-07 (the day after the entry deadline of 2026-12-06 16:05 UTC).

Context at build time (2026-12-05 ~16:37 UTC): BTC crashed from ~$53,000
to a $41,541 capitulation low on ~$3.8B of forced liquidations, then
bounced to ~$42,500. The call is a partial recovery: dip buyers defend
the $42,000 round level and push price back to reclaim the $44,000
breakdown level into the close.

Deterministic, stdlib only, no network, no files read.
"""

import os

ENTRY = (
    "Bitcoin closes at $44,000. "
    "After the $3.8B liquidation flush to the $41,541 capitulation low, "
    "dip buyers defend $42,000 and push price back to reclaim the "
    "$44,000 breakdown level."
)


def main() -> None:
    # Gate self-check, mirroring the bounty gate: UTF-8 text of
    # 1 to 280 characters, not only white space, one exact price.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY.count("$44,000") == 2, "call price must appear exactly"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
