# tiny-checkers

A 4 KB checkers engine (English draughts) in pure-stdlib Python 3.13 for
make.fun tiny-checkers-01-run-20261201.

`main.py` is the whole engine: bitboard move generation (compulsory
captures, multi-jumps, crowning ends the move), alpha-beta search with a
transposition table and capture quiescence, to a fixed node budget per move
(iterative deepening, depth up to 9) — never a clock, so replays match.
Evaluation is material (man 100, king 200) plus piece-square terms for
advancement, centre and back-rank guard.

It talks to the trial env only: `POST /game` serves the game in play,
`POST /move` plays one of its `legal_moves`.
