import time

from configs.game_config import MAX_STEPS
from core.environment import BoardGameEnv


def run_match(
    agent_one,
    agent_two,
    max_steps=MAX_STEPS,
    render=False,
    render_delay=0.0,
    visualizer=None,
    match_name=None,
    game_number=None,
    player_one_name=None,
    player_two_name=None,
    scores=None,
    starting_player=1,
):
    env = BoardGameEnv(max_steps=max_steps)
    agents = {1: agent_one, -1: agent_two}
    state = env.reset(starting_player=starting_player)

    if render:
        if match_name:
            print(f"\n=== {match_name} ===")
        print(f"starting player: {'X' if starting_player == 1 else 'O'}")
        print(env.render())
    if visualizer is not None:
        visualizer.show_state(
            state,
            game_number=game_number,
            player_one_name=player_one_name,
            player_two_name=player_two_name,
            scores=scores,
        )

    while not env.done:
        player = state["current_player"]
        legal_actions = env.get_legal_actions(state)
        if not legal_actions:
            if render:
                print()
                print("draw: no non-repeating legal actions available")
            if visualizer is not None:
                visualizer.show_state(
                    state,
                    game_number=game_number,
                    player_one_name=player_one_name,
                    player_two_name=player_two_name,
                    winner=0,
                    scores=scores,
                )
            return 0

        action = agents[player].select_action(state, legal_actions)
        state, reward, done, info = env.step(action)

        if render:
            print()
            print(f"player={player}, action={action}, reward={reward}")
            print(env.render())
            if render_delay > 0:
                time.sleep(render_delay)
        if visualizer is not None:
            visualizer.show_state(
                state,
                game_number=game_number,
                player_one_name=player_one_name,
                player_two_name=player_two_name,
                action=action,
                reward=reward,
                winner=info["winner"] if done else None,
                scores=scores,
            )

        if done:
            if render:
                print(f"winner: {info['winner']}")
            return info["winner"]
    return 0
