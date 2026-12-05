#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

Writes one committed Bitcoin price call to /output/entry.txt.

Deterministic and offline: the call is grounded in the live market as of
5 Dec 2026 ~08:47 WIB (BTC $43,596, down 17.4% in 24h, after dropping below
$46,000; down ~13% in a day and ~19% in a week per the bounty rules) and
baked into the program, so the grading sandbox (which has no network)
reproduces it byte for byte.
"""

import os

CALL = (
    "Bitcoin falls to $40,000 within 48 hours: losing $46,000 flushed "
    "leveraged longs, and with no real bid below, the cascade runs to "
    "$40,000 before any bounce."
)


def main() -> None:
    # The gate requires 1-160 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars"
    assert CALL.strip(), "call must not be only whitespace"
    assert CALL.count("\n") == 0, "call must be a single line"
    # The judge brief needs a committed direction, a price level and a
    # timeframe in one sentence: guard that all three markers are present
    # so a future edit cannot silently ship a hedged or level-free call.
    assert "$40,000" in CALL, "call must name its price level"
    assert "48 hours" in CALL, "call must name its timeframe"
    assert CALL.startswith("Bitcoin falls"), "call must commit a direction"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    # Verify the file on disk is exactly the call the gate will read.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == CALL, "written entry differs from call"
    print(f"Wrote {len(CALL)} chars to {path}")


if __name__ == "__main__":
    main()
