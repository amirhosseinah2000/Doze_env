from agents.student_agents.heuristic_student.agent import StudentAgent as HeuristicStudent
from core.environment import BoardGameEnv


def parse_action(raw):
    nums = [int(part.strip()) for part in raw.split(",")]
    if len(nums) != 4:
        raise ValueError("Enter four integers: remove_r,remove_c,place_r,place_c")
    return ((nums[0], nums[1]), (nums[2], nums[3]))


def main():
    env = BoardGameEnv()
    bot = HeuristicStudent()
    state = env.reset()

    while not env.done:
        print(env.render())
        player = state["current_player"]
        legal_actions = env.get_legal_actions(state)
        if not legal_actions:
            print("Game over. draw: no non-repeating legal actions available")
            break

        if player == 1:
            raw = input("Your action remove_r,remove_c,place_r,place_c: ")
            action = parse_action(raw)
            if action not in legal_actions:
                print("Illegal action.")
                continue
        else:
            action = bot.select_action(state, legal_actions)
            print(f"Bot action: {action}")

        state, reward, done, info = env.step(action)
        if done:
            print(env.render())
            print(f"Game over. reward={reward}, info={info}")


if __name__ == "__main__":
    main()
