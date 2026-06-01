import pytest

from core.environment import BoardGameEnv
from core.encoder import encode_state
from core.rules import apply_action


def test_reset_returns_mdp_state():
    env = BoardGameEnv()
    state = env.reset()
    assert "board" in state
    assert state["current_player"] == 1


def test_step_applies_action_and_switches_turn():
    env = BoardGameEnv()
    state = env.reset()
    action = env.get_legal_actions(state)[0]
    next_state, reward, done, info = env.step(action)
    assert next_state["current_player"] == -1
    assert reward in (-1.0, 0.0, 1.0)
    assert isinstance(done, bool)
    assert "winner" in info


def test_illegal_action_is_rejected():
    env = BoardGameEnv()
    env.reset()
    with pytest.raises(ValueError):
        env.step(((0, 2), (1, 1)))


def test_repeating_state_action_is_filtered_from_current_game():
    env = BoardGameEnv()
    env.state = {
        "board": (
            (1, 0, 0),
            (0, -1, -1),
            (1, -1, 1),
        ),
        "current_player": 1,
    }
    repeating_action = ((2, 2), (0, 1))
    repeated_state = apply_action(env.state, repeating_action)
    env.visited_state_keys = {
        encode_state(env.state),
        encode_state(repeated_state),
    }

    legal_actions = env.get_legal_actions(env.state)

    assert repeating_action not in legal_actions
    assert legal_actions
