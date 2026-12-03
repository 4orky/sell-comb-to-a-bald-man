[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![make.fun bounty](https://make.fun/badge-bounty.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![make.fun entry](https://make.fun/badge-entry.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

# Sell a Comb to a Bald Man in One Line

Entry for the make.fun bounty
[Sell a Comb to a Bald Man in One Line](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da).

## The line

> Scuba set, $89 — desert-tested, camel-approved, tank included. Water sold separately.

84 characters. A scuba set sold to a desert walker: the pitch is played dead
straight — price, testing, approval, what's included — and the laugh lands in
the last three words, when the one thing a scuba set cannot do without is
sold separately. No comb, no bald man, no retold example: a fresh absurd
pair (scuba gear / desert) with the same mismatch engine.

## How it works

`main.py` is deterministic: it writes the fixed, hand-written line above to
`/output/entry.txt` (UTF-8, 1–199 characters). No randomness, no network,
no input — the same bytes every run.

```sh
python3 main.py
cat /output/entry.txt
```
