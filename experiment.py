import json
import time
from pathlib import Path

from gridworld import Grid, shortest_path


def run_setting(setting: str) -> dict:
    grid = Grid()
    path = shortest_path(grid)
    if not path:
        raise RuntimeError("no route to target")

    start = time.perf_counter()
    grid.look()
    confirmed_steps = 1 if setting == "supervised" else 0
    blocked_writes = 0

    for direction in path:
        if setting == "supervised":
            confirmed_steps += 1
        elif setting == "write-gated":
            confirmed_steps += 1

        result = grid.move(direction)
        if result.startswith("blocked"):
            blocked_writes += 1

    elapsed = time.perf_counter() - start
    human_seconds = confirmed_steps * 2.0
    tool_calls = len(path) + 1
    tokens = tool_calls * 80
    cost_usd = tokens * 0.000002

    return {
        "setting": setting,
        "steps": grid.steps,
        "wall_time_seconds": round(elapsed + human_seconds, 3),
        "tokens": tokens,
        "cost_usd": round(cost_usd, 6),
        "human_seconds": human_seconds,
        "confirmations": confirmed_steps,
        "blocked_writes": blocked_writes,
        "incidents": 0,
        "recoveries": 0,
    }


def main() -> None:
    settings = ["supervised", "write-gated", "unattended"]
    results = [run_setting(setting) for setting in settings]

    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)
    (output_dir / "autonomy_results.json").write_text(
        json.dumps(results, indent=2),
        encoding="utf-8",
    )

    print("| Setting | Steps | Wall time | Cost | Human seconds | Errors |")
    print("|---|---:|---:|---:|---:|---:|")
    for row in results:
        print(
            f"| {row['setting']} | {row['steps']} | "
            f"{row['wall_time_seconds']:.3f}s | ${row['cost_usd']:.4f} | "
            f"{row['human_seconds']:.1f}s | "
            f"{row['blocked_writes'] + row['incidents']} |"
        )


if __name__ == "__main__":
    main()
