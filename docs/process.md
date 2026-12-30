## The whole process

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
    else work fails
        Machine ->> Broker: failed
        Broker ->> API: failed
        Note over API: state = Failure
    end

    Client ->> API: GET /commands/{id}
    API -->> Client: 200 OK (command ID, current state)

```
