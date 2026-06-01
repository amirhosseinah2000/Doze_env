from core.actions import get_legal_actions
from core.encoder import copy_state, encode_state
from core.rewards import get_reward
from core.rules import apply_action, initial_board, is_terminal
from configs.game_config import BOARD_SIZE, MAX_STEPS


class BoardGameEnv:
    def __init__(self, size=BOARD_SIZE, max_steps=MAX_STEPS):
        self.size = size
        self.max_steps = max_steps
        self.state = None
        self.done = False
        self.steps = 0
        self.visited_state_keys = set()

    def reset(self, starting_player=1):
        if starting_player not in (1, -1):
            raise ValueError("starting_player must be 1 or -1.")
        self.state = {
            "board": initial_board(self.size),
            "current_player": starting_player,
        }
        self.done = False
        self.steps = 0
        self.visited_state_keys = {encode_state(self.state)}
        return copy_state(self.state)

    def step(self, action):
        if self.done:
            raise RuntimeError("Cannot step after terminal state. Call reset().")
        if self.state is None:
            self.reset()

        legal_actions = self.get_legal_actions(self.state)
        if action not in legal_actions:
            raise ValueError(f"Illegal action: {action}")

        acting_player = self.state["current_player"]
        next_state = apply_action(self.state, action)
        self.steps += 1

        terminal, winner = is_terminal(next_state["board"], self.steps, self.max_steps)
        reward = get_reward(winner, acting_player, terminal)
        self.done = terminal
        self.state = next_state
        self.visited_state_keys.add(encode_state(next_state))

        return copy_state(next_state), reward, self.done, {"winner": winner}

    def get_legal_actions(self, state=None):
        state = state or self.state
        legal_actions = get_legal_actions(state)
        if not self._uses_current_game_history(state):
            return legal_actions

        return [
            action
            for action in legal_actions
            if encode_state(apply_action(state, action)) not in self.visited_state_keys
        ]

    def _uses_current_game_history(self, state):
        return self.state is not None and state == self.state

    def render(self, state=None):
        state = state or self.state
        if state is None:
            state = self.reset()
        symbols = {1: "X", -1: "O", 0: "."}
        rows = [" ".join(symbols[cell] for cell in row) for row in state["board"]]
        return "\n".join(rows) + f"\nturn: {state['current_player']}"
