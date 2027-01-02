# Development milestones — AILIG-SDK

This file tracks concrete next steps for making the experimental SDK usable.  
Work stays exclusively in this repository. Changes to the AILIG core require prior discussion and permission.

## Current assessment (2027-01-01)

- **Not production-ready.** Experimental scope only.
- SDK-0 to SDK-4 implemented and covered by CI (Linux + Windows).
- SDK-5 partially implemented (benchmark scripts, local Qwen pilots, paired reviews, GPT-6.2-Sol participation, 120-task corpus preregistered).
- Missing for broader use: bilingual docs, simple quickstart examples, packaging polish, independent reproduction guides, and any expansion that stays within existing core APIs.

## Milestones

### M1 — Usability & documentation (completed 2027-01-01)
**Goal**: A developer can clone, build the basic adapter, and run a `Client.check` in under 10 minutes without reading the full proposal.  
**Deliverables**:
- Bilingual README with working quickstart ✅
- Minimal Python example under `examples/quickstart.py` ✅
- Clear environment-variable references in README ✅
**Acceptance**: Manual verification of the quickstart commands on Linux. (Pending full local build confirmation; CI already covers the underlying path.)

### M2 — SDK-5 evaluation completeness (in progress)
**Goal**: Benchmark and pilot scripts are self-contained and documented.  
**Deliverables**:
- Verify `benchmarks/ai_sdk/*.py` run against the built binary (scripts reviewed; full run requires core)
- Document the 120-task protocol and how to reproduce published results ✅ (README added; protocol remains in ROADMAP.md)
**Acceptance**: Scripts exit cleanly when given the correct binary path.

### M3 — Experimental packaging (partial)
**Goal**: Cleaner install story and metadata.  
**Deliverables**:
- Improved `pyproject.toml` (URLs, classifiers, long description) ✅
- Installation notes that isolate the Python client from the full core when only check is needed (quickstart in README covers the basic case)
**Acceptance**: `pip install -e './sdk/python[mcp]'` succeeds after a successful `cargo build --bin ailig-ai-sdk`.

### M4 — Tests & diagnostics
**Goal**: Failures produce clearer diagnostics; edge cases are covered.  
**Deliverables**:
- Additional unit/integration tests for malformed input, missing binaries, and budget boundaries
- CI remains green
**Acceptance**: Existing CI workflow passes; new tests are included.

### M5 — Controlled expansion
**Goal**: More operator-controlled examples without relaxing security boundaries.  
**Deliverables**:
- Example MCP configuration snippets
- Documented Budget presets
- Optional structured logging behind an environment variable
**Acceptance**: No new capabilities are exposed without explicit operator opt-in; core AILIG remains untouched.

### M6 — External evaluation readiness
**Goal**: A third party can reproduce basic check + authorized pure execution from the README alone.  
**Deliverables**:
- Reproduction checklist
- Sample receipts and expected outputs
- Explicit list of limitations and unsupported operations
**Acceptance**: Review against the original success criteria in the proposal document.

## Rules

- Do not modify the AILIG repository or its branches.
- Any suggested core change must be proposed here first with justification.
- Preserve operator authorization, resource limits, and the “AI proposes, deterministic validators authorize” principle.
- Update this file and `ROADMAP.md` when a milestone is completed or blocked.
