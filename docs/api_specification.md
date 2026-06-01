# API Specification

## Environment

```python
env = BoardGameEnv()
state = env.reset()
next_state, reward, done, info = env.step(action)
legal_actions = env.get_legal_actions(state)
```

## MDP

```text
S: board and current_player
A: legal placement actions, then legal REMOVE/PLACE actions
P: deterministic transition
R: terminal reward from acting player's perspective
gamma: configured by the learning algorithm
```

The sample policy-iteration student stores the value function from the
perspective of the player whose turn it is in that state. Because the next state
belongs to the opponent, the Bellman backup uses the negative value of the
successor state.
