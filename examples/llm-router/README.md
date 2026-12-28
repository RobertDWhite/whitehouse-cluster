# Model router with failover

Two servers expose the same model names. Requests go to the faster one, and to the backup only when the first refuses the connection or returns 502, 503, or 504.

- `proxy_buffering off` lets streamed tokens through as they are generated.
- `non_idempotent` allows POST retries. Most requests that hit it never reached a model, but a server that fails partway can process one twice, so avoid it for calls with side effects.
- `max_fails=0` on the backup keeps nginx from removing the last working server.
