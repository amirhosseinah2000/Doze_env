from agents.student_agents.policy_iteration_student.train_model import train_and_save


def main():
    policy = train_and_save()
    print(f"trained states: {len(policy)}")


if __name__ == "__main__":
    main()
