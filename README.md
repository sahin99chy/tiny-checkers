# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sahin99chy/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sahin99chy/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python. Negamax alpha-beta with iterative
deepening by fixed node budget, a transposition table, capture-first move
ordering, quiescence through forced captures, and a material plus
piece-square evaluation. It plays the make.fun Tiny Checkers trial through
the env protocol: `POST /game` starts a game, `POST /move` sends a move.
