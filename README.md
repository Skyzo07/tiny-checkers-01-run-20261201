# Tiny Checkers — 4 KB checkers engine

[![make.fun](https://make.fun/badge/entry/Skyzo07/tiny-checkers-01-run-20261201)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![make.fun](https://make.fun/badge/competition/tiny-checkers-01-run-20261201)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![make.fun](https://make.fun/badge/live/Skyzo07/tiny-checkers-01-run-20261201)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in 4,064 bytes of Python 3.13 (standard library only).
`main.py` is the whole engine: it plays the house ladder through the env
at `MAKEFUN_ENV_URL` (`POST /game`, `/move`), one game after another.

## Design

- **Board:** 32 dark squares as bitboards (black, white, kings as Python ints).
- **Moves:** full multi-jump enumeration (compulsory capture, crowning ends
  the move), with the whole jump path carried so the env gets `a3c5e7`.
- **Search:** negamax alpha-beta with iterative deepening to depth 12,
  a transposition table shared across the whole trial, one killer move
  per ply, and capture quiescence (a leaf is never a position with a
  capture to make). No clock is ever read.
- **Budget:** a fixed node count per move, set by the piece count —
  4,000 nodes with 20+ pieces, 8,000 with 12–19, 16,000 with 11 or
  fewer — so the search goes deepest in the endgame where it matters.
  An iteration that passes the budget is dropped whole; the last whole
  depth's move stands. A lone legal move is played at once.
- **Evaluation:** material (man 100, king 200) plus piece-square terms
  for men (advance, centre, back-rank) and kings (centralisation),
  plus a trade term that makes the side ahead in material more ahead
  as pieces come off — the same shape as the house engines' eval.
- **Determinism:** fixed node budgets only, no wall clock, no unseeded
  randomness, so a replay plays the same moves.

## Strength

Measured locally against mirrors of the house engines (same search and
eval shape, king 130). The 6k-budget version scored **Elo 1207** on the
practice trial (3 wins, 15 draws, 6 losses in 24 games, all against
depth-8 and the 32k-node search — the trial adapts to your level).
The shipped version trims the node budgets to 4k/8k/16k so a 24-game
trial stays inside the 360 s thinking clock even on a grader slower
than this VM; in spot checks it still beats depth-2 4–0 and draws and
wins against depth-6. Per-move time is ~0.1–0.25 s on this VM, well
inside the 10 s limit. Full numbers live in `probe-results.md` in the
workspace.

## Files

- `main.py` — the engine (4,064 bytes)
- `LICENSE` — MIT
