import json
import sys
from pathlib import Path

from agentic_props import CHECKS


def load_trace(path: str) -> list[dict]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("trace"), list):
        return data["trace"]
    raise ValueError("trace JSON must be a list or an object with a 'trace' list")


def audit(path: str) -> int:
    trace = load_trace(path)
    score = 0
    width = 14
    print(f"AUDIT {path}")
    for check in CHECKS:
        result = check(trace)
        score += 20 if result.passed else 0
        flag = "PASS" if result.passed else "FAIL"
        print(f" {result.name:<{width}} {flag:<5} {result.reason}")
    print(f" {'AGENTIC SCORE':<{width}} {score}/100")
    return score


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python audit.py <trace.json>", file=sys.stderr)
        raise SystemExit(2)
    raise SystemExit(0 if audit(sys.argv[1]) >= 60 else 1)
