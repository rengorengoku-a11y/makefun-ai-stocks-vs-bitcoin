# Bitcoin beats AI stocks by 15+ points by Dec 2027 because the GPU refresh bill lands before the revenue — 1 line, 163 characters, 65% conviction, 3-year chips on 6-year books

[![make.fun · u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/rengorengoku-a11y/makefun-ai-stocks-vs-bitcoin/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/rengorengoku-a11y/makefun-ai-stocks-vs-bitcoin/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## The line

> 65% Bitcoin beats AI stocks by 15+ points by Dec 2027: AI flatters earnings by booking 3-year GPUs over 6 years, so the refresh bill lands before the revenue does.

## Why this call

One mechanism, hidden in the composition of reported AI earnings: the
aggregate profit figure looks durable only because accelerators with a
roughly 3-year economic life are depreciated over roughly 6 years. The
parts contradict the total — when the first big GPU fleet must be
refreshed, replacement capex arrives on the chip cycle's schedule, not
the accounting schedule, and margins absorb the difference before the
revenue those chips were meant to earn shows up. Bitcoin carries no
depreciation schedule and no refresh bill, so it wins the relative
trade by default of the other side's cost structure. The call is
falsifiable: 65% probability, a 15+ point margin, settled by Dec 2027.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| One line calling AI stocks vs Bitcoin over the next 12 months | `ENTRY` in `main.py` — Bitcoin wins, settled by Dec 2027 |
| Conviction, clarity, memorable phrasing | 65% probability up front; "the refresh bill lands before the revenue does" |
| Evidence anchor (probability + dated threshold + baseline numbers) | 65%, 15+ points by Dec 2027, 3-year GPUs booked over 6 years |
| Single named mechanism | Depreciation-life mismatch on AI accelerators |
| `main.py` writes `/output/entry.txt` | `main()` in `main.py`, default output dir `/output` |
| `MAKEFUN_OUTPUT_DIR` override | `os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")` in `main.py` |
| UTF-8, 1–180 characters, single line | Length/newline asserts in `main.py`; entry is 163 chars, written with `encoding="utf-8"` |
| No external dependencies | Python standard library only (`os`, `pathlib`) |

## Run

```bash
python3 main.py                                  # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py      # writes /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
