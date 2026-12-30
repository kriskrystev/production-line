# Command Lifecycle
1. **Client asks for a task**: calls POST /machines/{id}/commands on the API with {"action": "action_name"} in the body
2. **The API records the command** as Pending and publishes it to the broker. The client gets is response right away, without waiting for the work.
3. **The broker delivers it** to the machine (the Simulator). With QoS 1, it can arrive more than once.
4. **The machine starts** and sends `started`. The API moves the command to `Started`.
5. **The machine works** for N to M seconds.
6. **The machine reports the result**: `completed` moves the command to `Success`, and `failed` (about T% of the time) moves it to `Failure`.
7. **The client checks the state** at any time with GET /commands/{id}