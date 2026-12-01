# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/error0702/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/error0702/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,075 bytes of Python 3.13, written for the
make.fun tiny-checkers bounty: the strongest engine that fits in 4 KB.

## How it plays

The engine talks to the trial environment at `MAKEFUN_ENV_URL`. It asks
for the game in play, then answers each of its turns with one move, in
the squares the piece stands on in turn, for example `c3d4` or `a3c5e7`.
When the game is over it asks for the next one, and when the trial is
done it exits.

## The search

It is an alpha-beta search with a transposition table, deepened one ply
at a time until a fixed node budget runs out, so every trial replays the
same moves. Captures are searched past the leaf, because the rules make
a capture compulsory and a position with a capture to make is never a
leaf. Moves are ordered by the transposition table, then by captures,
crowns, two killer moves a ply and a history table, which keeps the
node count down.

The evaluation counts material, a man 100 and a king 130, with
piece-square terms for men and kings and a term that rewards the side
ahead in material more as pieces come off the board.

The node budget grows as pieces leave the board, so the endgame gets a
deeper look while the whole trial stays inside its 360 seconds of
thinking. The slowest move seen in grading took under half a second.

## Run it

Point the engine at a trial environment and run it with Python 3.13.
It needs no third-party packages and reads no other file of this
repository; `main.py` alone is the engine.

```sh
MAKEFUN_ENV_URL=<trial-environment-url> python3 main.py
```

## Practice result

A local practice trial against the house ladder gave Elo 1,252, above
the house baseline. The engine is deterministic: the same positions
played twice give the same moves and the same node counts.

## Files

- `main.py` — the whole engine, 4,075 bytes, standard library only.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the entry's claim file.

## License

MIT. See `LICENSE`.
