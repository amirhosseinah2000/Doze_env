# Game Rules

The board size is configured in `configs/game_config.py` and starts from an
empty board.

- `1` is player one.
- `-1` is player two.
- `0` is an empty cell.

During the placement phase, each turn the current player must:

1. Place one piece in an empty cell.

After each player has `PIECES_PER_PLAYER` pieces, each turn the current player
must:

1. Remove one of their own pieces.
2. Place that piece in one empty cell.

The turn then switches to the opponent.

A player wins by creating `PIECES_PER_PLAYER` consecutive pieces in a row,
column, or diagonal. If the game reaches the maximum step limit, the result is
a draw.
