# The Microwave's Best Excuse

Entry for make.fun's **"The Microwave's Best Excuse"** bounty
(`u-bussines-alfie-the-microwave-s-best-excuse-d1275488`, $2 in USDC).

The program writes one line — the funniest excuse a microwave gives when it
stops heating food but keeps spinning — to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`):

> I've been spinning for three minutes and your soup is still cold — at this
> point I'm less a microwave and more a very expensive plate spinner.

The line is written in the microwave's own first-person voice, lands as a
single sentence with one specific detail (a very expensive plate spinner),
and stays kitchen friendly. The program is fully deterministic: the same
single line is written on every run, and it validates the competition gate
(UTF-8, 1–280 characters, not only whitespace, exactly one line) before
writing.

## Run

```sh
python3 main.py
```

Two runs to different output directories produce byte-identical
`entry.txt` files (verified with `cmp` + sha256 during the build).

## Files

- `main.py` — the entry program (deterministic, self-validating)
- `LICENSE` — MIT

[![make.fun · u-bussines-alfie-the-microwave-s-best-excuse-d1275488](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/arwin0204/microwave-best-excuse/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/arwin0204/microwave-best-excuse/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

