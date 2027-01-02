# Reproduction checklist

Minimum steps a third party can follow to verify the experimental SDK on Linux (Windows is analogous; use `.exe` and PowerShell env vars).

## 1. Prerequisites

- Git
- Stable Rust (2024 edition compatible)
- Python 3.12
- Network access to clone the pinned core

## 2. Basic check (read-only)

```sh
git clone https://github.com/RagnorEsper/AILIG-SDK.git
cd AILIG-SDK
git clone https://github.com/RagnorEsper/AILIG.git core
git -C core checkout --detach fc089151ea6a8f53d6a474bc60fd98aa9efd501d

cargo build --locked --bin ailig-ai-sdk
python -m pip install -e './sdk/python'

export AILIG_SDK_BIN="$(pwd)/target/debug/ailig-ai-sdk"
python examples/quickstart.py
```

Expected: JSON with `"status": "success"` for both `capabilities` and `check`.

## 3. Authorized pure execution (optional)

```sh
cargo build --locked --bin ailig-ai-runner --example sdk_supervisor_fixture
export AILIG_RUNNER_BIN="$(pwd)/target/debug/ailig-ai-runner"
export AILIG_ENABLE_EXECUTION=1

python - <<'PY'
from ailig_ai_sdk.execution import Executor, Budget
src = "ailig 0.1\nmodule demo\nprofile pure\nlet x:i32 = 1\nreturn x\n"
print(Executor(os.environ["AILIG_RUNNER_BIN"], authorized=True).execute(src))
PY
```

(Requires `import os`.) Execution is denied without `authorized=True`.

## 4. Notes

- The core commit is pinned. Newer AILIG revisions are not guaranteed to work.
- No network, file, or mutation tools are exposed to the model by default.
- Full integration tests: see the main README (`PYTHONPATH=core python -m unittest ...`).
- This checklist does not replace a security review or the distribution gates of the AILIG project.
