```mermaid
stateDiagram-v2
    [*] --> Pending : command sent
    Pending --> Started : started
    Pending --> Success : completed
    Pending --> Failure : failed

    Started --> Success : completed
    Started --> Failure : failed

    Success --> [*]
    Failure --> [*]
```

## What happens when a message arrives

**Rule 1: a final state never changes. If it's a final state and something else comes in as a state change - always Ignore**

**Rule 2: a repeated message changes nothing. If Started and another started comes, ignore it.**

**Success and Failure ignore all states because they are considered final.**

**Results are accepted while `Pending`. The `started` message can be lost or arrive late. If the machine reports `completed` or `failed`, the work is over, so the API trusts the results. Ignoring it would leave the commad `Pending` forever**


| Current state | `started` arrives | `completed` arrives | `failed` arrives |
|---------------|-------------------|---------------------|------------------|
| `Pending`     | → `Started`       | → `Success`         | → `Failure`      |
| `Started`     | Ignore            | → `Success`         | → `Failure`      |
| `Success`     | Ignore            | Ignore              | Ignore           |
| `Failure`     | Ignore            | Ignore              | Ignore           |

