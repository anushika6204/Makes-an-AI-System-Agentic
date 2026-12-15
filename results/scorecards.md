## Topic 1 gridworld agent

```text
goal           PASS  distinct goals seen: {'reach the target'}
environment    PASS  9 external observations
observation    PASS  step 2 used prior observation
action         PASS  mutating calls: ['move', 'move', 'move', 'move', 'move', 'move', 'move', 'move']
autonomy       PASS  human ratio 0.00
AGENTIC SCORE  100/100
```

## Plain chatbot

```text
goal           FAIL  distinct goals seen: {"answer the user's question", 'follow-up'}
environment    FAIL  0 external observations
observation    FAIL  no observation influenced a later step
action         FAIL  mutating calls: []
autonomy       FAIL  human ratio 1.00
AGENTIC SCORE  0/100
```

## Fixed workflow

```text
goal           PASS  distinct goals seen: {'process all approved rows'}
environment    PASS  4 external observations
observation    PASS  step 4 used prior observation
action         PASS  mutating calls: ['update_row']
autonomy       PASS  human ratio 0.00
AGENTIC SCORE  100/100
```