# RL Board Game - Policy Iteration Project

This project is a small MDP-based framework for a turn-based board game with
an initial placement phase followed by REMOVE/PLACE actions.

Board size and related game constants are configured in
`configs/game_config.py`.

The MDP contract is:

- State: board plus current player
- Action: place a piece during setup, then remove/place after setup
- Transition: deterministic action application and player turn switch
- Reward: computed from the acting player's perspective
- Policy: mapping from encoded state to legal action

## Terminal Commands

Use this Python environment in PowerShell:

```powershell
C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe
```

Run one random game in text mode:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/main.py
```

Train the sample Policy Iteration student:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/agents/student_agents/policy_iteration_student/train_model.py
```

Train the sample Value Iteration student:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/agents/student_agents/value_iteration_student/train_model.py
```

Run the tournament in text mode:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/tournament.py
```

Run the tournament with GUI:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/tournament.py --gui --render-delay 1
```

Learning students train before the tournament and save a board-size-specific
file such as `saved_policy_3x3_p3.pkl`. During tournament play, `agent.py` only
loads the saved file for the current config and uses it for action selection.
See `docs/training_guide.md`.

## Game Config

Edit `configs/game_config.py` to change the board size:

```python
BOARD_SIZE = 3
PIECES_PER_PLAYER = BOARD_SIZE
MAX_STEPS = 100
```

For a 4x4 game, use:

```python
BOARD_SIZE = 4
PIECES_PER_PLAYER = BOARD_SIZE
MAX_STEPS = 200
```

After changing this file, trainable students such as `policy_iteration_student`
and `value_iteration_student` must run `train_model.py` again before the
tournament. Each board size writes a separate saved policy file.

## Student Agent API

Each student submission is a folder under `agents/student_agents/`.
The folder must contain `agent.py` with a `StudentAgent` class that implements:

```python
select_action(state, legal_actions)
```

For example:

```text
agents/student_agents/my_student/agent.py
```

To play manually against selected agents, add `"manual_player"` to
`SELECTED_STUDENTS` in `tournament.py`. The manual player is not included when
`SELECTED_STUDENTS` is empty.

`state` is a dictionary:

```python
{
    "board": tuple[tuple[int, ...], ...],
    "current_player": int,
}
```

During placement, `action` is:

```python
(None, (place_row, place_col))
```

After both players have `PIECES_PER_PLAYER` pieces, `action` is:

```python
((remove_row, remove_col), (place_row, place_col))
```

Cells use `0` for empty, `1` for player one, and `-1` for player two.
The board starts empty. Players place pieces one by one until each player has
`PIECES_PER_PLAYER` pieces, then the game switches to REMOVE/PLACE moves.
