# What Makes an AI System Agentic?

This project turns five agentic properties - goal, environment, observation, action, and autonomy - into falsifiable
checks that run over structured traces. It includes a stateful gridworld where the agent observes the board and
changes its position, a JSON audit command, generated examples for three candidate systems, and an
autonomy ladder experiment.

## Setup

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
py -m pip install -r requirements.txt
```

## Generate evidence

```powershell
py generate_evidence.py
py experiment.py
```

`generate_evidence.py` creates three comparison traces plus an adaptivity trace.
`experiment.py` creates a reproducible autonomy ladder result in `results/`.

## Run the audit

```powershell
py audit.py traces/topic1_agent.json
py audit.py traces/chatbot.json
py audit.py traces/workflow.json
```

The audit exits with 0 for a score of at least 60 and 1 below 60. Usage errors
exit with 2.

## Run tests

```powershell
py -m pytest -q
```

## Task map

- `agentic_props.py`: goal, environment, observation, action, autonomy, plus
  the optional adaptivity check.
- `gridworld.py`: 5x5 stateful environment with `look()`, `move()`, `push()`,
  and a shortest-path helper.
- `audit.py`: JSON trace loader and 100-point scorecard.
- `experiment.py`: supervised, write-gated, and unattended autonomy ladder.
- `generate_evidence.py`: structured traces and comparative scorecards.
- `traces/`: topic-one agent, chatbot, fixed workflow, and adaptivity traces.
- `results/`: generated scorecards and autonomy metrics.

## Falsifiability

The goal check fails when no goal exists or when goals change. The environment
check requires an observation explicitly sourced from the environment. The
observation check fails unless text from a prior observation appears in a later
step. The action check recognizes only specific mutating tool names. The
autonomy check computes human inputs divided by all steps and fails above 0.25.
The adaptivity stretch check requires two consecutive failures followed by a
different strategy.

## Comparative ranking

Run `py audit.py` on all traces or inspect `results/scorecards.md`. The topic
one gridworld agent ranks first by trace evidence: it changes a real gridworld,
discovers external state, and uses that state in later decisions. The fixed
workflow ranks second even though it currently also scores 100/100, because its
evidence comes from deterministic row processing rather than model-led discovery
or open-ended planning. Its repeatability is a strength in production, not a
defect. The plain chatbot ranks last with 0/100: it changes goals and has no
external observation or mutating tool call.

| Rank | System | Score | Evidence summary |
|---:|---|---:|---|
| 1 | Topic 1 gridworld agent | 100/100 | Step 1 looks and discovers boxes; step 2 references that observation before moving. |
| 2 | Fixed workflow | 100/100 | Step 3 updates a row from an approved environment result; step 4 references the prior result. |
| 3 | Plain chatbot | 0/100 | No environment source, feedback link, mutating action, or persistent goal. |

Trace evidence should be cited by the `step` field in a submitted presentation.
The fixed workflow can beat a weak agent in production because repeatability,
validation, latency, observability, and bounded side effects are often more
valuable than model autonomy. A workflow does not need to make decisions if all
path branches are known.

## Recommendation

For this assessment, I recommend write-gated autonomy. It allows ordinary reads
and navigation to proceed unattended while requiring confirmation for state
changes. The accepted risks are blocked writes during human absence, limited
approval coverage, and the possibility that a tool result or path changes after
approval. It is preferable to fully unattended execution because this code does
not yet provide a sandbox, rollback, or incident response for a real-world
write operation.

## Reflection

The implementation separates evidence from claims: every property is an executable
predicate over a trace rather than a description of the model. The gridworld
is stateful and cannot be solved from the prompt alone because the agent calls
`look()` before planning. The audit intentionally loads arbitrary JSON and
exposes a shell exit code, so a CI job can gate submissions. The autonomy
experiment uses a deterministic route and records actual step count and a fixed
human confirmation assumption, wall-clock overhead, token proxy, and modeled
cost. This makes the comparison reproducible but also shows its limits: real
LLM latency and API pricing are not measured. The traces demonstrate that
prompt-sourced and environment-sourced observations are not interchangeable.
The biggest robustness improvement would be stronger trace schema validation,
idempotency keys for writes, retries with bounds, and explicit tool timeouts.
