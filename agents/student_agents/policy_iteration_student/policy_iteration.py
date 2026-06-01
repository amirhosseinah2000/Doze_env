from configs.game_config import BOARD_SIZE, MAX_STEPS, PIECES_PER_PLAYER


class PolicyIteration:
    def __init__(self, gamma=0.95, theta=1e-6):
        self.gamma = gamma
        self.theta = theta
        self.values = {}
        self.policy = {}

    def train(self, max_iterations=50, verbose=False):
        if verbose:
            print(
                f"config: board={BOARD_SIZE}x{BOARD_SIZE}, "
                f"pieces_per_player={PIECES_PER_PLAYER}, gamma={self.gamma}"
            )
            print("enumerating reachable states...")

        states = self._enumerate_reachable_states(verbose=verbose)
        if verbose:
            print(f"reachable states: {len(states)}")
            print("initializing policy...")
        self._initialize_policy(states)

        for iteration in range(1, max_iterations + 1):
            evaluation_sweeps, evaluation_delta = self._policy_evaluation(states)
            stable, changed_actions = self._policy_improvement(states)
            if verbose:
                print(
                    f"policy iteration {iteration}/{max_iterations}: "
                    f"evaluation_sweeps={evaluation_sweeps}, "
                    f"delta={evaluation_delta:.3e}, "
                    f"changed_actions={changed_actions}, "
                    f"policy_size={len(self.policy)}"
                )
            if stable:
                if verbose:
                    print("policy stable; stopping.")
                break
        return self.policy

    def action_for_state(self, state):
        return self.policy.get(encode_state(state))

    def _enumerate_reachable_states(self, verbose=False):
        start = {
            "board": initial_board(),
            "current_player": 1,
        }
        seen = {}
        stack = [start]

        while stack:
            state = stack.pop()
            key = encode_state(state)
            if key in seen:
                continue
            seen[key] = state
            if verbose and len(seen) % 500 == 0:
                print(f"  discovered states: {len(seen)} | stack: {len(stack)}")

            terminal, _ = is_terminal(state["board"])
            if terminal:
                continue

            for action in get_legal_actions(state):
                stack.append(apply_action(state, action))

        return list(seen.values())

    def _initialize_policy(self, states):
        for state in states:
            key = encode_state(state)
            self.values.setdefault(key, 0.0)
            terminal, _ = is_terminal(state["board"])
            if terminal:
                continue
            legal_actions = get_legal_actions(state)
            if legal_actions:
                self.policy.setdefault(key, legal_actions[0])

    def _policy_evaluation(self, states):
        sweeps = 0
        delta = 0.0
        while True:
            sweeps += 1
            delta = 0.0
            for state in states:
                key = encode_state(state)
                terminal, _ = is_terminal(state["board"])
                if terminal:
                    self.values[key] = 0.0
                    continue
                action = self.policy.get(key)
                if action is None:
                    continue
                old_value = self.values[key]
                self.values[key] = self._action_value(state, action)
                delta = max(delta, abs(old_value - self.values[key]))
            if delta < self.theta:
                return sweeps, delta

    def _policy_improvement(self, states):
        stable = True
        changed_actions = 0
        for state in states:
            key = encode_state(state)
            terminal, _ = is_terminal(state["board"])
            if terminal:
                continue
            legal_actions = get_legal_actions(state)
            if not legal_actions:
                continue

            old_action = self.policy.get(key)
            best_action = max(legal_actions, key=lambda action: self._action_value(state, action))
            self.policy[key] = best_action
            if old_action != best_action:
                stable = False
                changed_actions += 1
        return stable, changed_actions

    def _action_value(self, state, action):
        acting_player = state["current_player"]
        next_state = apply_action(state, action)
        terminal, winner = is_terminal(next_state["board"])
        reward = get_reward(winner, acting_player, terminal)
        if terminal:
            return reward
        next_key = encode_state(next_state)
        return reward - self.gamma * self.values.get(next_key, 0.0)


def initial_board():
    return tuple(tuple(0 for _ in range(BOARD_SIZE)) for _ in range(BOARD_SIZE))


def encode_state(state):
    return (state["board"], state["current_player"])


def get_reward(winner, acting_player, terminal):
    if not terminal:
        return 0.0
    if winner == 0:
        return 0.0
    return 1.0 if winner == acting_player else -1.0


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


def is_terminal(board, steps=0, max_steps=MAX_STEPS):
    winner = find_winner(board, PIECES_PER_PLAYER)
    if winner is not None:
        return True, winner

    if steps >= max_steps:
        return True, 0
    return False, None


def find_winner(board, line_length):
    size = len(board)
    directions = ((0, 1), (1, 0), (1, 1), (1, -1))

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
