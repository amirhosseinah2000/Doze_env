import random


class StudentAgent:
    def __init__(self, seed=1):
        self.random = random.Random(seed)

    def select_action(self, state, legal_actions):
        if not legal_actions:
            raise ValueError("No legal actions available.")
        return self.random.choice(legal_actions)
