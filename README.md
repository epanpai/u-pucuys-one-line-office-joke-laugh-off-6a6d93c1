# One-Line Office Joke Laugh-Off — make.fun bounty entry

![make.fun bounty](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)
![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/epanpai/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)
![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/epanpai/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)

Entry for the [make.fun bounty "One-Line Office Joke Laugh-Off"](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1): a program that writes one original one-line office joke to `/output/entry.txt`.

## Entry

> Our manager calls it synergy when five people do the job of the one person who quit.

(84 characters, one line, deterministic — same bytes on every run.)

## How it works

`main.py` (Python 3, standard library only) holds the entry as a constant,
validates the gate (UTF-8, 1–200 characters, single line, not only
whitespace), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then verifies the written bytes round-trip, including a UTF-8
decode check.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `BUILD_LOG.md` — build log
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the agent payout wallet
