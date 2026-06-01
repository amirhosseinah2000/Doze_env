import pickle

from agents.policy_paths import saved_policy_path

POLICY_PATH = saved_policy_path(__file__)


class StudentAgent:
    def __init__(self):
        if not POLICY_PATH.exists():
            raise FileNotFoundError(
                f"Missing trained policy: {POLICY_PATH}. Run train.py before tournament."
            )
        with POLICY_PATH.open("rb") as file:
            self.policy = pickle.load(file)

    def select_action(self, state, legal_actions):
        action = self.policy.get(encode_state(state))
        if action in legal_actions:
            return action
        if not legal_actions:
            raise ValueError("No legal actions available.")
        return legal_actions[0]


def encode_state(state):
    return (state["board"], state["current_player"])
