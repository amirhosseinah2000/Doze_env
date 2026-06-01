# Training Guide

Students may train their agents before the tournament. During the tournament,
`agent.py` should only load saved knowledge and choose actions. It should not
train during tournament matches.

If `configs/game_config.py` changes, trainable agents must be trained again so
their saved policy matches the new board size and rules.

## Expected Student Folder

Example for a learning agent:

```text
agents/student_agents/my_student/
    __init__.py
    agent.py
    train_model.py
    my_algorithm.py
    saved_policy_3x3_p3.pkl
```

- `train_model.py`: trains the agent and writes a saved file.
- `saved_policy_3x3_p3.pkl`: saved knowledge used in the tournament. The exact
  name depends on `BOARD_SIZE` and `PIECES_PER_PLAYER`.
- `agent.py`: loads the saved file and implements `StudentAgent.select_action`.

## Train Policy Iteration Student

PowerShell:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/agents/student_agents/policy_iteration_student/train_model.py
```

Expected output:

```text
trained states: 4974
saved policy: .../agents/student_agents/policy_iteration_student/saved_policy_3x3_p3.pkl
```

## Train Value Iteration Student

PowerShell:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/agents/student_agents/value_iteration_student/train_model.py
```

Expected output:

```text
trained states: 4974
saved policy: .../agents/student_agents/value_iteration_student/saved_policy_3x3_p3.pkl
```

## Use A Trained Student In Tournament

Add the folder name to `SELECTED_STUDENTS` in `tournament.py`:

```python
SELECTED_STUDENTS = [
    "policy_iteration_student",
    "value_iteration_student",
    "heuristic_student",
]
```

Then run the tournament:

```powershell
& C:/Users/optimus/miniconda3/envs/env312_cu12/python.exe d:/Education/U4/EECS/140402/RL/RL_1405/assignment_1/v260530/tournament.py --gui --render-delay 1
```

If the saved policy for the current board config is missing, the learning agent
raises an error and asks you to run its `train_model.py` first.
