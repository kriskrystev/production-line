# The whole process

## Command Lifecycle
1. **Client asks for a task**: calls POST /machines/{id}/commands on the API with {"action": "action_name"} in the body
2. **The API records the command** as Pending and publishes it to the broker along with a generated UUID. The client gets is response right away, without waiting for the work.
3. **The broker delivers it** to the machine (the Simulator). With QoS 1, it can arrive more than once.
4. **The machine starts** and sends `started`. The API moves the command to `Started`.
5. **The machine works** for 2 to 5 seconds.
6. **The machine reports the result**: `completed` moves the command to `Success`, and `failed` (about T% of the time) moves it to `Failure`.
7. **The client checks the state** at any time with GET /commands/{UUID}


```mermaid
sequenceDiagram
    autonumber
    participant Client
    participant API
    participant Broker
    participant Machine

    Client ->>API: POST /machines/{id}/commands
    Note over API: create command ID, state = Pending
    API ->> Broker: command
    API -->> Client: 202 Accepted (command ID, Pending)

    Broker ->> Machine: command
    Machine ->> Broker: started
    Note over Machine: Runs for about 2-5 seconds
    Broker ->> API: started
    Note over API: state = Started

    alt work succeeds
        Machine ->> Broker: completed
        Broker ->> API: completed
        Note over API: state = Success
    else work fails(10 % of the time)
        Machine ->> Broker: failed
        Broker ->> API: failed
        Note over API: state = Failure
    end

    Client ->> API: GET /commands/{id}
    API -->> Client: 200 OK (command ID, current state)

```