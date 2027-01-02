# AI SDK benchmarks (SDK-5)

Scripts for blind scoring of model outputs against canonical AILIG-G references using the local validator.

## Prerequisites

```sh
cargo build --locked --bin ailig-ai-sdk
pip install -e './sdk/python'
export AILIG_SDK_BIN="$(pwd)/target/debug/ailig-ai-sdk"   # or pass the path explicitly
```

## Scoring responses

```sh
python benchmarks/ai_sdk/score.py target/debug/ailig-ai-sdk benchmarks/ai_sdk/control.json
```

Expects a JSON list of objects with `blind_id`, `mode`, `case`, `reference` (source) and `source` (model answer). Scoring requires exact canonical SHA-256 identity.

## Published pilots

- `pilot.py` — original three-task pilot (product / repair / ambiguous).
- `paired.py` — paired free-revision vs SDK-feedback revision.
- `codex_model.py` — adapter for Codex CLI sessions.

Raw responses and results are committed under this directory. The 120-task corpus protocol is described in `ROADMAP.md`.

These scripts do not collect new model outputs; they only score previously collected responses against the pinned core validator.
