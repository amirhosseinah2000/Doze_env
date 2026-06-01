from agents.student_agents.random_student.agent import StudentAgent as RandomStudent
from tournament.leaderboard import leaderboard_items, score
from tournament.round_robin import run_round_robin
from tournament.student_loader import load_student_agents


def test_round_robin_returns_stats():
    results = run_round_robin(
        {"a": RandomStudent(seed=1), "b": RandomStudent(seed=2)},
        games_per_pair=2,
    )
    assert set(results) == {"a", "b"}
    assert sum(results["a"].values()) == 2


def test_round_robin_keeps_symbols_fixed_and_alternates_starter():
    agent_a = RecordingAgent()
    agent_b = RecordingAgent()

    run_round_robin(
        {"a": agent_a, "b": agent_b},
        games_per_pair=2,
        max_steps=8,
    )

    assert set(agent_a.seen_players) == {1}
    assert set(agent_b.seen_players) == {-1}
    assert agent_a.empty_board_turns == [1]
    assert agent_b.empty_board_turns == [-1]


def test_tournament_loads_student_agent_folders():
    agents = load_student_agents()
    assert "random_student" in agents
    assert "heuristic_student" in agents
    assert "policy_iteration_student" in agents


def test_tournament_loads_selected_student_agent_folders():
    agents = load_student_agents(["random_student", "heuristic_student"])
    assert set(agents) == {"random_student", "heuristic_student"}


def test_tournament_loads_manual_player_when_selected():
    agents = load_student_agents(["manual_player"])
    assert set(agents) == {"manual_player"}


def test_empty_student_selection_loads_all_folders():
    agents = load_student_agents([])
    assert "random_student" in agents
    assert "heuristic_student" in agents
    assert "policy_iteration_student" in agents
    assert "manual_player" not in agents


def test_leaderboard_orders_best_results_first():
    results = {
        "middle": {"wins": 1, "losses": 1, "draws": 1},
        "best": {"wins": 2, "losses": 0, "draws": 0},
        "last": {"wins": 0, "losses": 2, "draws": 0},
    }

    assert [name for name, _ in leaderboard_items(results)] == [
        "best",
        "middle",
        "last",
    ]


def test_leaderboard_score_penalizes_losses():
    assert score({"wins": 2, "losses": 3, "draws": 1}) == 4


class RecordingAgent:
    def __init__(self):
        self.seen_players = []
        self.empty_board_turns = []

    def select_action(self, state, legal_actions):
        self.seen_players.append(state["current_player"])
        if all(value == 0 for row in state["board"] for value in row):
            self.empty_board_turns.append(state["current_player"])
        return legal_actions[0]
