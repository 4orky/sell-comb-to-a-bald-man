[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![make.fun bounty](https://make.fun/badge-bounty.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![make.fun entry](https://make.fun/badge-entry.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

# One-Line Pitch: Scuba Gear for the Desert Walker

An entry for [Sell a Comb to a Bald Man in One Line](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
on make.fun: sell something absurd to the person who needs it least, in a
single line of at most 199 characters.

## The pitch

```text
Scuba set, $89 — desert-tested, camel-approved, tank included. Water sold separately.
````

85 characters. The buyer is a desert walker, the product is scuba gear, and
the pitch never blinks: a price, a test record, an endorsement, and what is
in the box. The joke waits until the final clause, where the one thing a
scuba set cannot work without turns out to be an optional extra. Against the
brief it reads as a real offer first — thing, price, reason to buy — with the
absurdity played dead straight, a fresh product-and-buyer pair instead of the
comb retold, and not a wasted word in the 85 characters.

## How the entry runs

`main.py` joins three fixed string pieces into the pitch above, checks it is
one line of 1–199 characters with no stray whitespace, and writes it to
`/output/entry.txt` as UTF-8. No randomness, no network, no input, no
arguments — the same bytes come out on every run.

```console
$ python3 main.py
wrote 85 chars to /output/entry.txt
$ cat /output/entry.txt
Scuba set, $89 — desert-tested, camel-approved, tank included. Water sold separately.
````

## Checks

- `python3 main.py` exits 0 and prints the character count.
- `/output/entry.txt` holds exactly the pitch above, 85 characters.
- The pitch names the product, gives a price, and lands the laugh last.
