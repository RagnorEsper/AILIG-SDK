# Development roadmap — AILIG-SDK

Autonomous plan. When the user says "continue", execute the next incomplete step below until the project is ready for external experimental evaluation or a real impediment appears.

**Rules**
- Only modify this repository (AILIG-SDK).
- Never touch the AILIG core repository or its branches without explicit prior permission and justification.
- Preserve operator authorization, resource limits, and the principle “AI proposes, deterministic validators authorize”.
- After each step, update this file with progress and push.

**Current status (2027-01-01)**  
All sequential steps 1–9 completed. Experimental SDK is documented and usable for local read-only check, opt-in pure execution, and workspace proposals. Not production-ready.

## Sequential steps

1. **Docs & quickstart (DONE)**  
   Bilingual README + `examples/quickstart.py` + environment-variable guidance.

2. **Benchmark documentation (DONE)**  
   `benchmarks/ai_sdk/README.md` explaining scoring scripts.

3. **Package metadata (DONE)**  
   Improved `pyproject.toml` classifiers, URLs, authors.

4. **Clearer client diagnostics (DONE 2027-01-01)**  
   Improved error messages in `sdk/python/ailig_ai_sdk/client.py` (missing binary, timeout, non-zero exit, non-JSON). Added `sdk/python/tests/test_client_diagnostics.py` (no core required).

5. **MCP configuration example (DONE 2027-01-01)**  
   Added `examples/mcp-config.json` and `examples/mcp-config.md` showing a minimal local stdio MCP server setup with `AILIG_SDK_BIN` and optional execution/workspace variables.

6. **Budget presets & docs (DONE 2027-01-01)**  
   Added `docs/sdk/execution.md` with default ranges and three common presets (default / tight / generous). Linked from `docs/sdk/README.md`.

7. **Reproduction checklist (DONE 2027-01-01)**  
   Added `docs/sdk/REPRODUCTION.md` with exact commands for basic `check` and optional authorized pure execution.

8. **Edge-case tests (DONE 2027-01-01)**  
   Expanded `test_client_diagnostics.py` and added `test_execution_edge.py` covering Budget bounds, missing authorization, and type checks. No core binary required.

9. **Final readiness review (DONE 2027-01-01)**  
   Appended a readiness section to `ROADMAP.md` stating what is ready for local experimental use and what remains blocked (independent reproduction, security/distribution gates, core API changes).

## How to continue
User says “continue” → execute the next incomplete step, push the change, update the status marker above, and stop only for a real impediment (need for core changes, missing credentials, or a design decision that requires user input).
