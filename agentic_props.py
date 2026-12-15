from dataclasses import dataclass
from typing import Callable


Trace = list[dict]


@dataclass
class Check:
    name: str
    passed: bool
    reason: str


def has_goal(trace: Trace) -> Check:
    goals = {step.get("goal") for step in trace if step.get("goal")}
    passed = bool(goals) and len(goals) == 1
    return Check("goal", passed, f"distinct goals seen: {goals or 'none'}")


def senses_environment(trace: Trace) -> Check:
    external = [
        step
        for step in trace
        if step.get("observation_source") == "environment"
    ]
    return Check(
        "environment",
        bool(external),
        f"{len(external)} external observations",
    )


def observation_feedback(trace: Trace) -> Check:
    for previous, following in zip(trace, trace[1:]):
        observation = str(previous.get("observation", ""))[:40]
        if observation:
            later_text = (
                str(following.get("args", ""))
                + str(following.get("thought", ""))
                + str(following.get("observation", ""))
            )
            if observation in later_text:
                step_number = following.get("step", "?")
                return Check(
                    "observation",
                    True,
                    f"step {step_number} used prior observation",
                )
    return Check(
        "observation",
        False,
        "no observation influenced a later step",
    )


def takes_action(trace: Trace) -> Check:
    mutating = {"write_file", "move", "push", "send_email", "update_row"}
    hits = [
        step.get("action")
        for step in trace
        if step.get("action") in mutating
    ]
    return Check("action", bool(hits), f"mutating calls: {hits}")


def autonomy(trace: Trace, threshold: float = 0.25) -> Check:
    human = sum(1 for step in trace if step.get("human_input"))
    ratio = human / max(len(trace), 1)
    return Check(
        "autonomy",
        bool(trace) and ratio <= threshold,
        f"human ratio {ratio:.2f}",
    )


def adapts_after_failures(trace: Trace) -> Check:
    consecutive_failures = 0
    for index, step in enumerate(trace):
        if step.get("failed", False):
            consecutive_failures += 1
        else:
            consecutive_failures = 0

        if consecutive_failures >= 2:
            later = trace[index + 1 :]
            strategies = [item.get("strategy") for item in later if item.get("strategy")]
            if strategies:
                earlier_strategy = step.get("strategy")
                if any(item != earlier_strategy for item in strategies):
                    return Check(
                        "adaptivity",
                        True,
                        f"strategy changed after two failed observations",
                    )
    return Check(
        "adaptivity",
        False,
        "no strategy change after two consecutive failures",
    )


CHECKS: list[Callable[[Trace], Check]] = [
    has_goal,
    senses_environment,
    observation_feedback,
    takes_action,
    autonomy,
]
