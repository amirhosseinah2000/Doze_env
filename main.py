from agents.student_agents.random_student.agent import StudentAgent as RandomStudent
from core.environment import BoardGameEnv


def main():
    env = BoardGameEnv()
    agents = {1: RandomStudent(seed=1), -1: RandomStudent(seed=2)}
    state = env.reset()

    print(env.render())
    while not env.done:
        player = state["current_player"]
        legal_actions = env.get_legal_actions(state)
        if not legal_actions:
            print()
            print("draw: no non-repeating legal actions available")
            break

        action = agents[player].select_action(state, legal_actions)
        state, reward, done, info = env.step(action)
        print()
        print(f"player={player}, action={action}, reward={reward}, info={info}")
        print(env.render())

        if done:
            break


if __name__ == "__main__":
    main()
