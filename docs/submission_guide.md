# Submission Guide

Students should submit one folder. Put that folder inside:

```text
agents/student_agents/
```

The folder must contain an `agent.py` file with a `StudentAgent` class:

```python
class StudentAgent:
    def select_action(self, state, legal_actions):
        ...
```

The agent must return one action from `legal_actions`.

Example:

```text
agents/student_agents/my_student/
    agent.py
    helper.py
    model_data.py
```

The tournament runner automatically loads every subfolder that contains an
`agent.py` file.

## Manual Player

To play by hand, add `"manual_player"` to `SELECTED_STUDENTS` in `tournament.py`.
This player asks for moves in the terminal and can be used together with
`--gui`. It is not loaded by the automatic "all students" mode.

## Pretraining

Students may include a training script in their own folder. The tournament-time
`agent.py` should load saved knowledge and use it in `select_action`; it should
not train during the tournament. See `policy_iteration_student/train_model.py`
for an example that writes a board-size-specific saved policy such as
`saved_policy_3x3_p3.pkl`. More details are in `docs/training_guide.md`.

If `configs/game_config.py` changes, saved policies should be regenerated before
the tournament.

## State Format

```python
{
    "board": (
        (0, 0, 0),
        (0, 0, 0),
        (0, 0, 0),
    ),
    "current_player": 1,
}
```

## Action Format

During placement:

```python
(None, (place_row, place_col))
```

After setup:

```python
((remove_row, remove_col), (place_row, place_col))
```

Example:

```python
((0, 0), (1, 0))
```

## Restrictions

- Do not mutate the given state in place.
- Do not return actions outside `legal_actions`.
- Do not change the environment, tournament runner, or rules files.
