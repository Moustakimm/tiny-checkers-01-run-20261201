# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Moustakimm/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Moustakimm/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A strong checkers engine in 4 KB of Python for the make.fun
tiny-checkers-01-run-20261201 bounty: English draughts, Black moves first,
compulsory captures.

`main.py` is the whole engine: iterative-deepening alpha-beta with PVS, a
transposition table, killer moves, MVV capture ordering, quiescence through
forced captures, and a material + piece-square evaluation that grows as
pieces come off. It searches to a fixed node budget per move, so every
trial replays deterministically. Standard library only; it talks to the env
at `MAKEFUN_ENV_URL` and nothing else.
