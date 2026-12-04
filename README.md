# Tiny Checkers — 4KB Python Engine

A from-scratch 8x8 English draughts (checkers) engine in a single
`main.py` of 4,082 bytes (limit 4,096), Python 3.13 standard library only.
Built for the make.fun competition `tiny-checkers-01-run-20261201`.

## How it plays

- Bitboard move generation: compulsory captures, multi-jumps, crowning
  ends the move, no legal move loses, 40 plies without a capture draws,
  400-ply cap draws — OpenSpiel rules, verified against the kit env.
- Negamax alpha-beta with a transposition table, two killer moves and
  history heuristic; capture-extension quiescence (keep searching while
  captures exist at depth <= 0).
- Fixed 12,000-node budget per move (iterative deepening, depths 1–12;
  first iteration unlimited, later iterations dropped whole if the
  cumulative budget is exceeded). Never uses wall-clock time, so live
  and replay runs are move-for-move identical.
- Evaluation: material (man 100, king 130) + piece-square tables +
  a trade term that grows as pieces leave the board.
- Talks to the env over HTTP (`POST /game`, `/move`, `/resign`);
  randomness only from `MAKEFUN_TRIAL_SEED`.

## Practice result (trial-0, grade-local)

- Elo **940** (8 wins, 13 draws, 3 losses over 24 games)
- Total think time ~231 s of the 360 s trial clock; average ~178 ms/move,
  max ~375 ms/move; no time losses, no illegal moves.

## Run

```
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3.13 main.py
```

## License

MIT — see `LICENSE`.
