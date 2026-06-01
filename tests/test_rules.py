from core.actions import get_legal_actions
from core.rules import apply_action, initial_board, is_terminal


def test_initial_board_uses_configurable_size():
    board = initial_board(4)
    assert len(board) == 4
    assert all(len(row) == 4 for row in board)


def test_apply_action_moves_piece():
    state = {
        "board": (
            (1, 1, 0),
            (0, -1, 0),
            (-1, 1, -1),
        ),
        "current_player": 1,
    }
    next_state = apply_action(state, ((0, 0), (1, 0)))
    assert next_state["board"][0][0] == 0
    assert next_state["board"][1][0] == 1
    assert next_state["current_player"] == -1


def test_terminal_detects_line():
    board = (
        (1, 1, 1),
        (0, 0, 0),
        (0, -1, -1),
    )
    assert is_terminal(board) == (True, 1)


def test_terminal_detects_larger_board_line():
    board = (
        (1, 1, 1, 1),
        (0, 0, 0, 0),
        (0, -1, -1, 0),
        (0, 0, 0, -1),
    )
    assert is_terminal(board) == (True, 1)


def test_terminal_detects_configured_line_length_on_larger_board():
    board = (
        (0, 1, 1, 1),
        (0, 0, 0, 0),
        (0, -1, -1, 0),
        (0, 0, 0, -1),
    )
    assert is_terminal(board) == (True, 1)


def test_legal_actions_use_configured_piece_count():
    state = {
        "board": (
            (1, 1, 0),
            (0, -1, 0),
            (-1, 0, 0),
        ),
        "current_player": 1,
    }
    assert all(remove is None for remove, _place in get_legal_actions(state))
