from pathlib import Path

from configs.game_config import BOARD_SIZE, PIECES_PER_PLAYER


def saved_policy_path(anchor_file):
    filename = f"saved_policy_{BOARD_SIZE}x{BOARD_SIZE}_p{PIECES_PER_PLAYER}.pkl"
    return Path(anchor_file).with_name(filename)
