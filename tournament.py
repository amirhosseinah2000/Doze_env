import argparse

from configs.game_config import MAX_STEPS
from gui.match_visualizer import MatchVisualizer
from tournament.leaderboard import leaderboard_items, score
from tournament.round_robin import run_round_robin
from tournament.student_loader import load_student_agents


SELECTED_STUDENTS = [
    # "manual_player",
    # "random_student",
    # "heuristic_student",
    "policy_iteration_student",
]


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--render",
        action="store_true",
        help="show board states during tournament matches",
    )
    parser.add_argument(
        "--gui",
        action="store_true",
        help="show tournament matches in a graphical window",
    )
    parser.add_argument(
        "--fullscreen",
        action="store_true",
        help="start the GUI in fullscreen mode; press Escape to exit fullscreen",
    )
    parser.add_argument(
        "--render-delay",
        type=float,
        default=0.0,
        help="seconds to wait between rendered moves",
    )
    parser.add_argument(
        "--games-per-pair",
        type=int,
        default=4,
        help="number of games for each pair of agents",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=MAX_STEPS,
        help="maximum moves per game before declaring a draw",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    visualizer = None
    if args.gui:
        delay = args.render_delay if args.render_delay > 0 else 0.5
        visualizer = MatchVisualizer(delay=delay, fullscreen=args.fullscreen)

    agents = load_student_agents(SELECTED_STUDENTS)
    results = run_round_robin(
        agents,
        games_per_pair=args.games_per_pair,
        render=args.render,
        render_delay=args.render_delay,
        visualizer=visualizer,
        max_steps=args.max_steps,
    )
    for name, stats in leaderboard_items(results):
        print(
            name,
            {
                "points": score(stats),
                "wins": stats["wins"],
                "losses": stats["losses"],
                "draws": stats["draws"],
            },
        )

    if visualizer is not None:
        visualizer.wait_until_closed()


if __name__ == "__main__":
    main()
