# Tiny Checkers

A fresh 4 KB checkers engine (English draughts, OpenSpiel dialect) for
make.fun tiny-checkers-01-run-20261201.

Bitboard alpha-beta search with a transposition table, quiescence over
forced captures, capture-first move ordering, and a fixed node budget
per move (deterministic, no clock, no model calls). Talks to the env
at MAKEFUN_ENV_URL only.

MIT licensed.
