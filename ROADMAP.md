# Histórico e roadmap do SDK
## 31/12/2026 — AI SDK, início experimental

Proposta `7ebd86b`; adaptador JSON Rust `1264965` com descoberta e check sem execução. Testes escritos, não executados; nenhum aceite promovido.

## 31/12/2026 — SDK-0, SDK-1 e SDK-2 experimental

Sobre `0e91dcd`, corrigimos o teste de identidade que comparava proveniências
distintas. A API Rust e o cliente Python reutilizam o validador existente.
O servidor MCP stdio expõe descoberta e check. Testes locais em Windows
x86-64 com Rust GNU LLVM e Python 3.12 verificaram paridade em três fontes,
diagnóstico, limites e conexão MCP. A regressão de composição passou após
corrigir a decodificação de links percent-encoded. A matriz normativa e o
inventário foram verificados. A CI da revisão candidata permanece necessária.
Também passaram 160 testes Rust da suíte completa e 24 testes de composição
Python. Nenhuma execução ou mutação é exposta pelo SDK. Próximo marco SDK-3.

A [CI do SDK em d8bfacd](https://github.com/RagnorEsper/AILIG/actions/runs/52978124011)
concluiu com sucesso em Ubuntu e Windows.

## 31/12/2026 — SDK-3 experimental

Sobre `35633dd`, adicionamos o worker puro e o supervisor com limites de
recursos e cancelamento. A ferramenta MCP de execução exige opt-in do operador.
Os testes locais Windows cobrem execução, autorização, quotas, timeout,
cancelamento, concorrência, limites de CPU e memória e conexão MCP. A
[CI de 703e8dc](https://github.com/RagnorEsper/AILIG/actions/runs/52979464302)
passou em Windows e Linux. O isolamento é de recursos e
processo e pressupõe um executável confiável. SDK-4 segue pendente.

## 31/12/2026 — SDK-4 experimental

Sobre `7b7e8d5`, o workspace local reutiliza patches tipados do núcleo para
consultas, propostas e validação. Commit e rollback exigem autorização do host,
revisão esperada e transação SQLite. Os testes Windows cobrem conflitos
concorrentes, escopo, adulteração, replay de rollback e MCP. A
[CI de a90bcef](https://github.com/RagnorEsper/AILIG/actions/runs/52980704716)
passou em Windows e Linux. SDK-5 é a próxima etapa.

## Frente paralela AI Integration SDK

[Plano SDK-0–SDK-7](./AILIG%20AI%20Integration%20SDK.md). SDK-0 a SDK-4 estão implementados em escopo experimental. SDK-5 permanece pendente. Preservar as autorizações do operador e os limites do [guia SDK](./docs/sdk/README.md).

## SDK-5 experimental

O avaliador cego local usa Python 3.12 e o cliente SDK 0.1.0 sobre o núcleo
fc08915. Execute na raiz após compilar os binários e instalar o cliente.

    python benchmarks/ai_sdk/score.py target/debug/ailig-ai-sdk benchmarks/ai_sdk/control.json

No Windows use a extensão .exe. Cada linha da lista JSON identifica modelo
anonimizado, modalidade, caso, fonte de referência e resposta. O organizador
fixa as referências antes da coleta e guarda a chave dos modelos em separado.
A métrica exige identidade canônica exata, incluindo nomes. Soluções alternativas
equivalentes podem receber zero. O controle local acertou 1/1 com a referência
e 0/1 com entrada inválida. Adaptadores e coleta cega com modelos reais pendentes.
