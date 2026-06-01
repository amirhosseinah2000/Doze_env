from configs.game_config import PIECES_PER_PLAYER


def get_legal_actions(state):
    board = state["board"]
    player = state["current_player"]
    own_cells = []
    empty_cells = []

    for r, row in enumerate(board):
        for c, value in enumerate(row):
            if value == player:
                own_cells.append((r, c))
            elif value == 0:
                empty_cells.append((r, c))

    if len(own_cells) < PIECES_PER_PLAYER:
        return [(None, place) for place in empty_cells]

    return [(remove, place) for remove in own_cells for place in empty_cells]
