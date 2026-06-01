from agents.student_agents.policy_iteration_student.agent import StudentAgent
from agents.student_agents.policy_iteration_student.train_model import train_and_save


def test_policy_iteration_loads_saved_policy():
    train_and_save(max_iterations=5)
    agent = StudentAgent()
    assert agent.policy
