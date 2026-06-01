import importlib.util
import re
import sys
import types
from pathlib import Path


STUDENT_AGENTS_DIR = Path(__file__).parents[1] / "agents" / "student_agents"
MANUAL_PLAYER_DIR = Path(__file__).parents[1] / "agents" / "manual_player"


def load_student_agents(student_names=None, student_agents_dir=STUDENT_AGENTS_DIR):
    if student_names == []:
        student_names = None

    if student_names is not None:
        return {
            student_name: load_student_agent(student_name, student_agents_dir)
            for student_name in student_names
        }

    agents = {}
    for student_dir in sorted(student_agents_dir.iterdir()):
        if not student_dir.is_dir() or student_dir.name.startswith("__"):
            continue

        agent_file = student_dir / "agent.py"
        if not agent_file.exists():
            continue

        module = load_student_module(student_dir, agent_file)
        agent_class = getattr(module, "StudentAgent", None)
        if agent_class is None:
            raise AttributeError(f"{agent_file} must define a StudentAgent class.")
        agents[student_dir.name] = agent_class()
    return agents


def load_student_agent(student_name, student_agents_dir=STUDENT_AGENTS_DIR):
    if student_name == "manual_player":
        return load_agent_from_dir(MANUAL_PLAYER_DIR)

    student_dir = student_agents_dir / student_name
    return load_agent_from_dir(student_dir)


def load_agent_from_dir(student_dir):
    agent_file = student_dir / "agent.py"
    if not agent_file.exists():
        raise FileNotFoundError(f"Missing student agent file: {agent_file}")

    module = load_student_module(student_dir, agent_file)
    agent_class = getattr(module, "StudentAgent", None)
    if agent_class is None:
        raise AttributeError(f"{agent_file} must define a StudentAgent class.")
    return agent_class()


def load_student_module(student_dir, agent_file):
    safe_name = re.sub(r"\W|^(?=\d)", "_", student_dir.name)
    package_name = f"_student_submission_{safe_name}"
    module_name = f"{package_name}.agent"

    package = types.ModuleType(package_name)
    package.__path__ = [str(student_dir)]
    sys.modules[package_name] = package

    spec = importlib.util.spec_from_file_location(module_name, agent_file)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load student agent from {agent_file}")

    module = importlib.util.module_from_spec(spec)
    module.__package__ = package_name
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module
