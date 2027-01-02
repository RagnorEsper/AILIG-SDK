# Pure execution budgets (SDK-3)

The `Budget` dataclass in `ailig_ai_sdk.execution` limits pure AILIG-G execution.

## Defaults

| Field | Default | Allowed range |
|-------|---------|---------------|
| `wall_ms` | 3000 | 100–10000 |
| `cpu_seconds` | 2 | 1–5 |
| `memory_bytes` | 256 MiB | 64–512 MiB |
| `max_operations` | 256 | 1–256 |
| `max_output_bytes` | 64 KiB | 256–65536 |

## Presets

```python
from ailig_ai_sdk.execution import Budget

# Default (safe for most pure modules)
Budget()

# Tight (quick checks, small programs)
Budget(wall_ms=1000, cpu_seconds=1, memory_bytes=128*1024**2, max_operations=64)

# Generous (still within hard limits)
Budget(wall_ms=8000, cpu_seconds=4, memory_bytes=384*1024**2, max_operations=256)
```

Any value outside the allowed range raises `ValueError` at construction time.

Execution still requires:
- `Executor(..., authorized=True)`
- A trusted runner binary (`AILIG_RUNNER_BIN`)
- Operator opt-in via `AILIG_ENABLE_EXECUTION=1` when using MCP

The supervisor applies OS-level limits (Job Objects on Windows, `setrlimit` on Linux). The worker binary itself is trusted.
