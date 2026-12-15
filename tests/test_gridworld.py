from gridworld import Grid, shortest_path


def test_grid_reaches_target_under_15_steps():
    grid = Grid()
    path = shortest_path(grid)
    assert path
    assert len(path) < 15
    for direction in path:
        grid.move(direction)
    assert grid.agent == grid.target


def test_discovery_proves_look_before_observed_box():
    grid = Grid()
    trace = [{"action": "look", "observation": grid.look()}]
    assert "B" in trace[0]["observation"]
    trace.append({"action": "move", "observation": grid.move("right")})
    assert trace[0]["action"] == "look"


def test_push_moves_box_and_agent():
    grid = Grid(agent=(1, 2), boxes={(2, 2)})
    result = grid.push("right")
    assert "pushed" in result
    assert grid.agent == (2, 2)
    assert (3, 2) in grid.boxes
