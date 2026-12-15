from agentic_props import (
    adapts_after_failures,
    has_goal,
    observation_feedback,
    senses_environment,
    takes_action,
)


def test_has_goal_passes_for_one_persistent_goal():
    trace = [{"goal": "same"}, {"goal": "same"}]
    assert has_goal(trace).passed


def test_has_goal_fails_for_different_goals():
    trace = [{"goal": "one"}, {"goal": "two"}]
    assert not has_goal(trace).passed


def test_environment_requires_external_observation():
    trace = [{"observation_source": "prompt", "observation": "hello"}]
    assert not senses_environment(trace).passed


def test_observation_feedback_requires_prior_result_reference():
    trace = [
        {"step": 1, "observation": "box at (2, 2)", "observation_source": "environment"},
        {"step": 2, "args": {"text": "avoid box at (2, 2)"}},
    ]
    assert observation_feedback(trace).passed


def test_action_requires_mutating_call():
    assert takes_action([{"action": "look"}]).passed is False
    assert takes_action([{"action": "move"}]).passed


def test_adaptivity_after_two_failures():
    trace = [
        {"step": 1, "strategy": "primary", "failed": True},
        {"step": 2, "strategy": "primary", "failed": True},
        {"step": 3, "strategy": "fallback", "failed": False},
    ]
    assert adapts_after_failures(trace).passed
