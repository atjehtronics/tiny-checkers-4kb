# Tiny Checkers — a 4 KB Python checkers engine

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/atjehtronics/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/atjehtronics/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for make.fun's [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (3,501 bytes, Python 3.13, standard library only) is the whole
engine: full English-draughts move generation (forced captures, multi-jumps,
crowning ends the move), negamax alpha-beta search with iterative deepening
under a fixed node budget (never a clock, so replays match), a transposition
table, capture-only quiescence, and a material + piece-square evaluation
(man 100, king 290, advancement, back-rank guard, king centralisation).
It plays through the env at `MAKEFUN_ENV_URL`: `POST /game`, then
`POST /move` with moves as the squares the piece stands on (`c3d4`, `a3c5e7`).

Local practice trial (kit trial-0, run against the kit env + scorer):
Elo 1005–1031 in local trials, 249–294 s of the 360 s trial clock.
