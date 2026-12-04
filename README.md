# Tiny Checkers — 4KB Python Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kayfreegpt/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kayfreegpt/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A from-scratch 8x8 English draughts (checkers) engine in a single
`main.py` of 4,076 bytes (limit 4,096), Python 3.13 standard library only.
Built for the make.fun competition `tiny-checkers-01-run-20261201`.

## How it plays

- Bitboard move generation: compulsory captures, multi-jumps, crowning
  ends the move, no legal move loses, 40 plies without a capture draws,
  400-ply cap draws — OpenSpiel rules, verified against the kit env.
- Negamax alpha-beta with a transposition table, two killer moves and
  history heuristic; capture-extension quiescence (keep searching while
  captures exist at depth <= 0).
- Adaptive node budget per move (iterative deepening, depths 1–12;
  first iteration unlimited, later iterations dropped whole if the
  cumulative budget is exceeded): 36,000 nodes with 10 or fewer pieces,
  26,000 with 11–17, 19,000 with 18 or more. Never uses wall-clock time,
  so live and replay runs are move-for-move identical.
- Evaluation: material (man 100, king 130) + piece-square tables +
  a trade term that grows as pieces leave the board.
- Talks to the env over HTTP (`POST /game`, `/move`, `/resign`);
  randomness only from `MAKEFUN_TRIAL_SEED`.

## Practice result (trial-0, grade-local)

- Elo **~950–1030** across runs (best single trial 1029, 3 wins / 8 draws /
  13 losses over 24 games; another trial 1003, 9 wins / 9 draws / 6 losses).
  Single-trial Elo varies a lot because the house variation is redrawn
  each trial.
- No time losses, no illegal moves.

## Run

```
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3.13 main.py
```

## License

MIT — see `LICENSE`.
