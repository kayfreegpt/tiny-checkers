# Tiny Checkers v3 — 4KB Python Engine (full GPT design)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kayfreegpt/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kayfreegpt/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A from-scratch 8x8 English draughts (checkers) engine for the make.fun
competition `tiny-checkers-01-run-20261201`. The entrypoint `main.py` is
3,444 bytes (limit 4,096), produced by the kit's official compressor from
the readable source `engine.py` (9,063 bytes).

## Design (from GPT's DESIGN.md, rebuilt from scratch by Muse)

- Forced-move bypass: a lone legal move is returned with zero search.
- One deterministic work pool per game (720,000 nodes); each choice gets
  128 + min(phase cap - 128, pool / max(15, 44 - plies//2)); phase caps
  24,000 (18+ pieces), 32,000 (9-17), 42,000 (8 or fewer). Only nodes
  actually used above 128 are charged to the pool.
- Iterative negamax, depth cap 22, with root PVS (incumbent first, full
  window; challengers scouted with a null window, re-searched on beating
  alpha) and interruption rules that keep the last verified leader.
- PVS + guarded LMR inside the tree (depth >= 4, very late quiet
  non-promoting moves, skipping the killer, <= 6 pieces, and positions
  within 10 plies of the 40-ply draw; a reduced scout that raises alpha
  is re-scouted at full depth).
- Transposition table with mate-score normalisation; move ordering by TT
  move, captures, promotions, killer, history.
- Incremental side-relative evaluation (king 158, GPT piece-square tables,
  trade term (24-count)/80, endgame Chebyshev term for lone-king endings).
- One persistent HTTP connection to the env. No wall clock; deterministic.

## Practice result (trial-0, grade-local, two runs)

- Elo **1232** (6 wins, 11 draws, 7 losses) and **1205** (2 wins, 18 draws,
  4 losses); mean ~1219. Both above the 1100 target.
- Zero time losses, zero illegal moves. Trial wall time ~193-203 s.
- (Local grade-local flags every trial nondeterministic on replay — the
  known process-driver artifact; the dev grade is live-only per RULES.)

## Run

```
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3.13 main.py
```

## License

MIT — see `LICENSE`.
