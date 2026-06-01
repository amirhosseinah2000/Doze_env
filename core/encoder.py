def encode_state(state):
    return (state["board"], state["current_player"])


def copy_state(state):
    return {
        "board": tuple(tuple(row) for row in state["board"]),
        "current_player": state["current_player"],
    }
