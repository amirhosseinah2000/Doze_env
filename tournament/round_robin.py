from configs.game_config import MAX_STEPS
from tournament.match_runner import run_match


def run_round_robin(
    agents,
    games_per_pair=2,
    render=False,
    render_delay=0.0,
    visualizer=None,
    max_steps=MAX_STEPS,
):
    results = {
        name: {"wins": 0, "losses": 0, "draws": 0}
        for name in agents
    }
    names = list(agents)
    game_number = 0

    for i, first in enumerate(names):
        for second in names[i + 1:]:
            x_name = first
            o_name = second
            names_by_player = {1: x_name, -1: o_name}
            for game_index in range(games_per_pair):
                game_number += 1
                starting_player = 1 if game_index % 2 == 0 else -1
                starter_name = names_by_player[starting_player]
                match_name = (
                    f"{x_name} (X) vs {o_name} (O) "
                    f"game {game_index + 1}, starts: {starter_name}"
                )
                if visualizer is not None:
                    visualizer.show_new_match(
                        game_number,
                        x_name,
                        o_name,
                        results,
                    )
                winner = run_match(
                    agents[x_name],
                    agents[o_name],
                    max_steps=max_steps,
                    render=render,
                    render_delay=render_delay,
                    visualizer=visualizer,
                    match_name=match_name,
                    game_number=game_number,
                    player_one_name=x_name,
                    player_two_name=o_name,
                    scores=results,
                    starting_player=starting_player,
                )

                if winner == 0:
                    results[first]["draws"] += 1
                    results[second]["draws"] += 1
                else:
                    winner_name = names_by_player[winner]
                    loser_name = second if winner_name == first else first
                    results[winner_name]["wins"] += 1
                    results[loser_name]["losses"] += 1
                if visualizer is not None:
                    visualizer.show_new_match(
                        game_number,
                        x_name,
                        o_name,
                        results,
                        message="Score updated - next game will start",
                    )
    return results
