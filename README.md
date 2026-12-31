# AILIG AI Integration SDK

Integração experimental para agentes. Inclui adaptadores Rust, cliente Python, MCP local, supervisão da execução e propostas de alteração de grafos. O operador controla a autorização de execução e escrita.

- [Guia de uso](docs/sdk/README.md)
- [Proposta e etapas](AILIG%20AI%20Integration%20SDK.md)
- [Histórico e roadmap](ROADMAP.md)
- [Núcleo da linguagem](https://github.com/RagnorEsper/AILIG)

## Compilar e validar

Use Git, Rust estável e Python 3.12 em ambiente virtual. Na raiz deste repositório, prepare a revisão de referência do núcleo. O diretório local core não é versionado.

```sh
git clone https://github.com/RagnorEsper/AILIG.git core
git -C core checkout --detach fc089151ea6a8f53d6a474bc60fd98aa9efd501d
cargo build --locked --bins --examples
cargo test --locked --all-targets
python -m pip install -e './sdk/python[mcp]' -r core/ailig/requirements-dev.txt
PYTHONPATH=core python -m unittest discover -s tests/integration -p 'test_ai_*.py' -v
```

No PowerShell, defina `$env:PYTHONPATH = (Resolve-Path core).Path` antes de executar o último comando sem o prefixo `PYTHONPATH=core`.

O SDK consome a API pública do núcleo. Atualizações da revisão de referência precisam passar pela CI deste repositório em Linux e Windows. O AILIG pode ser compilado sem este SDK.

Código extraído de [AILIG em d166f77](https://github.com/RagnorEsper/AILIG/tree/d166f77618189332afcf9ce5ecab2e1cbd9afa1e), sob [Apache-2.0](LICENSE). Consulte [autoria](AUTHORS.md) e [avisos](NOTICE).
