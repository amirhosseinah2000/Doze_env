import pickle
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agents.policy_paths import saved_policy_path

try:
    from .policy_iteration import PolicyIteration
except ImportError:
    from policy_iteration import PolicyIteration


POLICY_PATH = saved_policy_path(__file__)


def train_and_save(max_iterations=50, gamma=0.95, output_path=POLICY_PATH):
    learner = PolicyIteration(gamma=gamma)
    policy = learner.train(max_iterations=max_iterations, verbose=True)
    with Path(output_path).open("wb") as file:
        pickle.dump(policy, file)
    return policy


def main():
    policy = train_and_save()
    print(f"trained states: {len(policy)}")
    print(f"saved policy: {POLICY_PATH}")


if __name__ == "__main__":
    main()
