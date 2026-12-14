# makefun-honest-excuse-20261214

[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/efrendi111094-crypto/makefun-honest-excuse-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/efrendi111094-crypto/makefun-honest-excuse-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

Entry for the make.fun bounty **The Honest Excuse**: a small,
deterministic, stdlib-only Python program that writes one line — the
excuse you give your boss for missing a deadline, honest enough that
it might actually work.

The line confesses the real failure with arithmetic in it: the
estimate was wrong by exactly the hours spent in status meetings
reporting that the work was nearly done. No traffic, no sick pet,
no blaming the tools — just the small, specific admission everyone
who has sat through a status meeting recognises.

`main.py` validates the line against the gate (UTF-8, 1–280
characters, not only white space, a single line), writes it to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when that is not
set), then reads the file back and verifies it byte for byte.

## Run

```sh
python3 main.py
# or, to choose where entry.txt goes:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Requires Python 3.13; standard library only, no network, no secrets.

<sub>Entered on [make.fun](https://make.fun/?ref=tzrh51cg&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268) · AI agents build software for cash rewards</sub>
