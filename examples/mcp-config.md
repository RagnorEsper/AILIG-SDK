# Minimal MCP configuration for the AILIG AI SDK

The experimental MCP server is started with:

```sh
python -m ailig_ai_sdk.mcp_server
```

It requires the environment variable `AILIG_SDK_BIN` pointing to a trusted `ailig-ai-sdk` binary.

## Example client config (JSON)

See `examples/mcp-config.json`.

## Optional features

| Variable | Effect |
|----------|--------|
| `AILIG_ENABLE_EXECUTION=1` + `AILIG_RUNNER_BIN` | Exposes the pure-execution tool (operator must authorize) |
| `AILIG_WORKSPACE_DB` + `AILIG_GRAPH_BIN` | Exposes inspect / propose / validate tools for an existing workspace |

Without these variables the server only announces the read-only `ailig_capabilities` and `ailig_check` tools.

The server uses stdio transport and the MCP SDK 1.26.0. Do not expose it over the network.
