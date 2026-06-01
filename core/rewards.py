def get_reward(winner, acting_player, terminal):
    if not terminal:
        return 0.0
    if winner == 0:
        return 0.0
    return 1.0 if winner == acting_player else -1.0
