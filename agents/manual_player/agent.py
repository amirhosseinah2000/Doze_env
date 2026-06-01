class StudentAgent:
    def select_action(self, state, legal_actions):
        if not legal_actions:
            raise ValueError("No legal actions available.")

        self._print_turn(state, legal_actions)
        while True:
            raw = input("Choose action number or coordinates: ").strip()
            try:
                action = self._parse_input(raw, legal_actions)
            except ValueError as error:
                print(error)
                continue

            if action in legal_actions:
                return action
            print("Illegal action. Pick one of the listed legal actions.")

    def _print_turn(self, state, legal_actions):
        player = state["current_player"]
        symbol = "X" if player == 1 else "O"
        print()
        print(f"Manual player turn: {symbol}")
        print(format_board(state["board"]))
        print("Legal actions:")
        for index, action in enumerate(legal_actions, start=1):
            print(f"  {index}. {format_action(action)}")
        print("Input examples: action number, 'row,col', or 'remove_r,remove_c,place_r,place_c'")

    def _parse_input(self, raw, legal_actions):
        if not raw:
            raise ValueError("Empty input.")

        if raw.isdigit():
            index = int(raw)
            if 1 <= index <= len(legal_actions):
                return legal_actions[index - 1]
            raise ValueError(f"Action number must be between 1 and {len(legal_actions)}.")

        parts = [part.strip() for part in raw.split(",")]
        if len(parts) not in (2, 4):
            raise ValueError("Enter an action number, row,col, or remove_r,remove_c,place_r,place_c.")

        try:
            nums = [int(part) for part in parts]
        except ValueError as exc:
            raise ValueError("Coordinates must be integers.") from exc

        if len(nums) == 2:
            return (None, (nums[0], nums[1]))
        return ((nums[0], nums[1]), (nums[2], nums[3]))


def format_board(board):
    symbols = {1: "X", -1: "O", 0: "."}
    return "\n".join(" ".join(symbols[value] for value in row) for row in board)


def format_action(action):
    remove, place = action
    if remove is None:
        return f"place {place}"
    return f"move {remove} -> {place}"
