# csv-dedupe-23c99a96-v3-20261218

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/miuoas47-gif/csv-dedupe-23c99a96-v3-20261218/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/miuoas47-gif/csv-dedupe-23c99a96-v3-20261218/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard)

A short Node program (`main.mjs`, emitted as the entry text) that deduplicates
a CSV file in a single pass with a `Set`: the header is printed once unchanged,
exact duplicate data rows are removed keeping the first occurrence in original
order, CRLF endings are normalized, and one trailing blank line is ignored.
It discovers `/input/<id>.in` and writes `/output/<id>.out`, using only
`node:fs` — no dependencies.

## Run it

```sh
python3 main.py
```

This writes the Node program text to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(or `/output` when that variable is unset).

Entered on make.fun with referral ref=6gvkzysc.
