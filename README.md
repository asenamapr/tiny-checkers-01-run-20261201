# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/asenamapr/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/asenamapr/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — a make.fun bounty entry for
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## Engine

`main.py` (4,051 bytes) is a bitboard alpha-beta engine, Python 3.13 stdlib only:

- 32-square integer bitboards, fixed node budget of 25,000 nodes per move
- Iterative deepening (depth cap 20) with a transposition table
- Captures-only quiescence search, killer-move ordering, root move reordering
- Phase-dependent king value and piece-square tables, no-capture draw rule
- Fully deterministic: every move derives from the position, the move history
  and `MAKEFUN_TRIAL_SEED` only — no clock, no unseeded randomness

## Practice results (local kit trials)

| Trial | Elo | W/D/L |
|-------|-----|-------|
| 0 | 1038 | 4/13/7 |
| 1 | 1127 | 5/14/5 |

Mean practice Elo **1082.5**, vs ~446 for a depth-7 checkers-lite baseline
replica on the same trial — comfortably above the house baseline.

## Run

Point the kit env server at a practice trial and run `python3 main.py` with
`MAKEFUN_ENV_URL` set; the engine plays all 24 gauntlet games itself.

## License

MIT — see [LICENSE](LICENSE).
