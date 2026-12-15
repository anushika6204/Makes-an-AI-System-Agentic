from dataclasses import dataclass, field
from collections import deque


@dataclass
class Grid:
    size: int = 5
    agent: tuple[int, int] = (0, 0)
    boxes: set[tuple[int, int]] = field(
        default_factory=lambda: {(2, 2), (3, 1)}
    )
    target: tuple[int, int] = (4, 4)
    steps: int = 0

    def look(self) -> str:
        rows = []
        for y in range(self.size):
            row = ""
            for x in range(self.size):
                cell = (x, y)
                if cell == self.agent:
                    row += "A"
                elif cell in self.boxes:
                    row += "B"
                elif cell == self.target:
                    row += "T"
                else:
                    row += "."
            rows.append(row)
        return "\n".join(rows)

    def move(self, direction: str) -> str:
        directions = {
            "up": (0, -1),
            "down": (0, 1),
            "left": (-1, 0),
            "right": (1, 0),
        }
        if direction not in directions:
            return f"invalid direction {direction}"

        dx, dy = directions[direction]
        x, y = self.agent[0] + dx, self.agent[1] + dy
        if not (0 <= x < self.size and 0 <= y < self.size):
            return "blocked: wall"
        if (x, y) in self.boxes:
            return "blocked: box"

        self.agent = (x, y)
        self.steps += 1
        reached = " | GOAL REACHED" if self.agent == self.target else ""
        return f"moved {direction} to {self.agent}{reached}"

    def push(self, direction: str) -> str:
        directions = {
            "up": (0, -1),
            "down": (0, 1),
            "left": (-1, 0),
            "right": (1, 0),
        }
        if direction not in directions:
            return f"invalid direction {direction}"

        dx, dy = directions[direction]
        box = (self.agent[0] + dx, self.agent[1] + dy)
        destination = (box[0] + dx, box[1] + dy)
        if box not in self.boxes:
            return "blocked: no box"
        if not (0 <= destination[0] < self.size and 0 <= destination[1] < self.size):
            return "blocked: wall"
        if destination in self.boxes:
            return "blocked: box"

        self.boxes.remove(box)
        self.boxes.add(destination)
        self.agent = box
        self.steps += 1
        return f"pushed {direction} box to {destination}"


def shortest_path(grid: Grid) -> list[str]:
    queue = deque([(grid.agent, [])])
    visited = {grid.agent}
    directions = {
        "up": (0, -1),
        "down": (0, 1),
        "left": (-1, 0),
        "right": (1, 0),
    }
    while queue:
        position, path = queue.popleft()
        if position == grid.target:
            return path
        for direction, (dx, dy) in directions.items():
            next_position = (position[0] + dx, position[1] + dy)
            if (
                0 <= next_position[0] < grid.size
                and 0 <= next_position[1] < grid.size
                and next_position not in grid.boxes
                and next_position not in visited
            ):
                visited.add(next_position)
                queue.append((next_position, path + [direction]))
    return []
