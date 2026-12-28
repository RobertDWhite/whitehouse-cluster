# Memory gate for unified-memory GPUs

On hosts where the CPU and GPU share memory, a model that starts while others are resident can exhaust the whole machine. The init container waits until enough memory is free.

vLLM can also count other processes' memory against its own budget on these hosts, so the KV cache it derives from a percentage varies between starts. Setting `--kv-cache-memory-bytes` makes it fixed.

The check runs once, before startup. It does not reserve memory, so two pods starting together can both pass.
