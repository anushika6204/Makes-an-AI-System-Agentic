import json
from pathlib import Path

from gridworld import Grid, shortest_path
from agentic_props import CHECKS


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def grid_trace() -> list[dict]:
    grid = Grid()
    trace = []
    initial_look = grid.look()
    trace.append({
        "step": 1,
        "goal": "reach the target",
        "action": "look",
        "args": {},
        "observation": "boxes at (2,2) and (3,1); target at (4,4)",
        "observation_source": "environment",
        "human_input": False,
    })

    for index, direction in enumerate(shortest_path(grid), start=2):
        trace.append({
            "step": index,
            "goal": "reach the target",
            "action": "move",
            "args": {
                "direction": direction,
                "prior_observation": "boxes at (2,2) and (3,1); target at (4,4)",
            },
            "observation": grid.move(direction),
            "observation_source": "environment",
            "human_input": False,
        })
    return trace


def plain_chatbot_trace() -> list[dict]:
    goal = "answer the user's question"
    return [
        {
            "step": 1,
            "goal": goal,
            "action": "respond",
            "args": {"text": "A general response"},
            "observation": "user saw response",
            "observation_source": "prompt",
            "human_input": True,
        },
        {
            "step": 2,
            "goal": "follow-up",
            "action": "respond",
            "args": {"text": "A second response"},
            "observation": "prompt text",
            "observation_source": "prompt",
            "human_input": True,
        },
    ]


def workflow_trace() -> list[dict]:
    trace = []
    for step in range(1, 5):
        trace.append({
            "step": step,
            "goal": "process all approved rows",
            "action": "update_row" if step == 3 else "look",
            "args": (
                {"row": 3, "prior_observation": "row 3 is approved"}
                if step == 3
                else {"row": step, "prior_observation": "row 3 is approved"}
                if step == 4
                else {}
            ),
            "observation": "row 3 is approved" if step == 3 else f"row {step}",
            "observation_source": "environment",
            "human_input": False,
        })
    return trace


def scorecard(name: str, trace: list[dict]) -> str:
    lines = [f"## {name}", "", "```text"]
    score = 0
    for check in CHECKS:
        result = check(trace)
        score += 20 if result.passed else 0
        flag = "PASS" if result.passed else "FAIL"
        lines.append(f"{result.name:<14} {flag:<5} {result.reason}")
    lines.append(f"{'AGENTIC SCORE':<14} {score}/100")
    lines.append("```")
    return "\n".join(lines)


def adaptivity_trace() -> list[dict]:
    return [
        {"step": 1, "strategy": "primary", "failed": True, "observation": "timeout",
         "observation_source": "environment", "goal": "complete task"},
        {"step": 2, "strategy": "primary", "failed": True, "observation": "timeout",
         "observation_source": "environment", "goal": "complete task"},
        {"step": 3, "strategy": "fallback", "failed": False, "observation": "success",
         "observation_source": "environment", "goal": "complete task",
         "action": "update_row"},
    ]


def main() -> None:
    traces = {
        "traces/topic1_agent.json": grid_trace(),
        "traces/chatbot.json": plain_chatbot_trace(),
        "traces/workflow.json": workflow_trace(),
        "traces/adaptivity.json": adaptivity_trace(),
    }
    for filename, trace in traces.items():
        write_json(Path(filename), trace)

    sections = [
        scorecard("Topic 1 gridworld agent", traces["traces/topic1_agent.json"]),
        scorecard("Plain chatbot", traces["traces/chatbot.json"]),
        scorecard("Fixed workflow", traces["traces/workflow.json"]),
    ]
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)
    (results_dir / "scorecards.md").write_text(
        "\n\n".join(sections),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
