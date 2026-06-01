from configs.game_config import PIECES_PER_PLAYER


def initial_board(size):
    if size < 2:
        raise ValueError("Board size must be at least 2.")
    return tuple(tuple(0 for _ in range(size)) for _ in range(size))


def piece_count(board, player):
    return sum(1 for row in board for value in row if value == player)


def is_placement_phase(board, pieces_per_player=PIECES_PER_PLAYER):
    return piece_count(board, 1) < pieces_per_player or piece_count(board, -1) < pieces_per_player


def apply_action(state, action):
    board = [list(row) for row in state["board"]]
    player = state["current_player"]
    remove, place = action
    pr, pc = place

    if board[pr][pc] != 0:
        raise ValueError("Place cell must be empty.")

    if remove is None:
        if piece_count(board, player) >= PIECES_PER_PLAYER:
            raise ValueError("Placement phase is over for this player.")
    else:
        rr, rc = remove
        if is_placement_phase(board):
            raise ValueError("Cannot remove pieces during placement phase.")
        if board[rr][rc] != player:
            raise ValueError("Remove cell must contain the current player's piece.")
        board[rr][rc] = 0

    board[pr][pc] = player
    return {
        "board": tuple(tuple(row) for row in board),
        "current_player": -player,
    }


def is_terminal(board, steps=0, max_steps=100):
    winner = find_winner(board, PIECES_PER_PLAYER)
    if winner is not None:
        return True, winner

    if steps >= max_steps:
        return True, 0
    return False, None


def find_winner(board, line_length):
    size = len(board)
    directions = (
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1),
    )

    for r in range(size):
        for c in range(size):
            player = board[r][c]
            if player == 0:
                continue
            for dr, dc in directions:
                end_r = r + (line_length - 1) * dr
                end_c = c + (line_length - 1) * dc
                if not (0 <= end_r < size and 0 <= end_c < size):
                    continue
                if all(board[r + i * dr][c + i * dc] == player for i in range(line_length)):
                    return player
    return None
