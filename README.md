# AILIG AI Integration SDK

**Experimental** AI integration layer for the AILIG systems language. Provides a Rust JSON adapter, Python client, local MCP server, supervised pure execution, and transactional graph workspace. The operator retains full control over execution authorization and writes.

**Status**: Experimental (SDK-0 to SDK-4 implemented; SDK-5 partial). Not ready for general production use. Requires the pinned AILIG core.

- [Usage guide](docs/sdk/README.md)
- [Proposal and stages](AILIG%20AI%20Integration%20SDK.md)
- [History and roadmap](ROADMAP.md)
- [Development milestones](DEVELOPMENT.md)
- [AILIG language core](https://github.com/RagnorEsper/AILIG)

---

## English

### Quick start (basic check only)

```sh
# Prerequisites: Git, stable Rust, Python 3.12
git clone https://github.com/RagnorEsper/AILIG-SDK.git
cd AILIG-SDK
git clone https://github.com/RagnorEsper/AILIG.git core
git -C core checkout --detach fc089151ea6a8f53d6a474bc60fd98aa9efd501d

cargo build --locked --bin ailig-ai-sdk
python -m pip install -e './sdk/python'

# Point the client at the built binary
export AILIG_SDK_BIN="$(pwd)/target/debug/ailig-ai-sdk"
python -c "
from ailig_ai_sdk import Client
c = Client('$AILIG_SDK_BIN')
print(c.capabilities())
src = 'ailig 0.1\nmodule demo\nprofile pure\nlet x:i32 = 1\nreturn x\n'
print(c.check(src))
"
```

For full tests, execution, or workspace features see the [usage guide](docs/sdk/README.md) and set the corresponding environment variables (`AILIG_ENABLE_EXECUTION`, `AILIG_RUNNER_BIN`, `AILIG_WORKSPACE_DB`, `AILIG_GRAPH_BIN`).

---

## Português

### Início rápido (somente check)

```sh
# Pré-requisitos: Git, Rust estável, Python 3.12
git clone https://github.com/RagnorEsper/AILIG-SDK.git
cd AILIG-SDK
git clone https://github.com/RagnorEsper/AILIG.git core
git -C core checkout --detach fc089151ea6a8f53d6a474bc60fd98aa9efd501d

cargo build --locked --bin ailig-ai-sdk
python -m pip install -e './sdk/python'

export AILIG_SDK_BIN="$(pwd)/target/debug/ailig-ai-sdk"
python -c "
from ailig_ai_sdk import Client
c = Client('$AILIG_SDK_BIN')
print(c.capabilities())
src = 'ailig 0.1\nmodule demo\nprofile pure\nlet x:i32 = 1\nreturn x\n'
print(c.check(src))
"
```

Para execução, workspace ou testes completos consulte o [guia de uso](docs/sdk/README.md).

---

## Compilar e validar (completo)

Use Git, Rust estável e Python 3.12 em ambiente virtual. O diretório `core` não é versionado.

```sh
git clone https://github.com/RagnorEsper/AILIG.git core
git -C core checkout --detach fc089151ea6a8f53d6a474bc60fd98aa9efd501d
cargo build --locked --bins --examples
cargo test --locked --all-targets
python -m pip install -e './sdk/python[mcp]' -r core/ailig/requirements-dev.txt
PYTHONPATH=core python -m unittest discover -s tests/integration -p 'test_ai_*.py' -v
```

No PowerShell: `$env:PYTHONPATH = (Resolve-Path core).Path`.

O SDK consome a API pública do núcleo. Atualizações da revisão de referência precisam passar pela CI deste repositório. O AILIG pode ser compilado sem este SDK.

Código extraído de [AILIG em d166f77](https://github.com/RagnorEsper/AILIG/tree/d166f77618189332afcf9ce5ecab2e1cbd9afa1e), sob [Apache-2.0](LICENSE). Consulte [autoria](AUTHORS.md) e [avisos](NOTICE).
