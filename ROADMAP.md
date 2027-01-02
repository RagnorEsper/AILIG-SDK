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

### Piloto SDK-5 com inferência local

Em b887fd2, duas variantes Qwen2.5-Coder-Instruct Q4_K_M responderam aos
mesmos três prompts de desenvolvimento. A acertou o reparo e B acertou a
geração. Cada uma obteve 1/2 módulos com identidade canônica exata no SDK.
B respondeu ABSTAIN ao caso incompleto. A falhou nesse caso. A amostra cobre
uma tentativa por tarefa e uma família. A avaliação usa IDs cegos no script,
com a associação conhecida pelo organizador. O conjunto reservado, a comparação
com ferramentas e a reprodução independente continuam pendentes.

Os arquivos A.json e B.json guardam respostas, tempos e tokens do runtime.
A coleta usou Edge headless em Windows x64, WebAssembly CPU com uma thread,
contexto 1024, temperatura zero, seed 42 e teto de 160 tokens. Três versões
do backend Python e uma tentativa nativa Node falharam na inicialização antes
da coleta. O coletor WebAssembly recebeu somente prompts e pesos.

- A usa Qwen/Qwen2.5-Coder-0.5B-Instruct-GGUF, SHA-256 1d9614638d18024d0fbb36575a15f1302a3adf044df10345688ec4f6e1c4ff32
- B usa Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF, SHA-256 cc324af070c2ecbfd324a30884d2f951a7ff756aba85cb811a6ec436933bb046

Na raiz, com o cliente instalado e o binário compilado, reproduza a pontuação
com o comando abaixo. Use a extensão .exe no Windows.

    python benchmarks/ai_sdk/pilot.py target/debug/ailig-ai-sdk benchmarks/ai_sdk/A.json benchmarks/ai_sdk/B.json

Para coletar novamente, copie collect.mjs para um diretório temporário e
instale nele playwright-core e @wllama/wllama@4.1.0 via npm. Gere prompts
a partir de benchmarks/ai_sdk com o cliente instalado.

    python -c "import pilot,json; print(json.dumps({k:pilot.PREFIX+v for k,v in pilot.TASKS.items()}))" > tasks.json

Execute no diretório temporário para cada modelo com os caminhos locais.

    node collect.mjs CAMINHO_EDGE CAMINHO_GGUF A < tasks.json > A.json

A pontuação remove espaços externos e um bloco Markdown envolvente.
O arquivo references.json contém os gabaritos definidos antes da coleta.

### SDK-5 — revisão pareada com o validador

O commit e4cb0a7 fixou quatro tarefas novas e os gabaritos antes da inferência.
O coletor passou a usar a pasta do adaptador para localizar o runtime após uma
falha de inicialização. O núcleo usado foi fc089151ea6a8f53d6a474bc60fd98aa9efd501d.
A e B seguem a associação do piloto anterior. Cada modelo produziu uma resposta
inicial por caso. Duas revisões receberam a mesma resposta e o mesmo pedido
de revisão. A segunda recebeu também a saída JSON de Client.check via subprocesso.
A ordem foi fixa, com revisão livre primeiro. A coleta usa prompts independentes
e compartilha o cache de prefixos dentro de cada lote. Os gabaritos entram na
pontuação após a coleta. As tarefas agora são públicas e integram o desenvolvimento.

| Modelo | Módulos iniciais | Revisão livre | Revisão com SDK | Abstenção adequada inicial / livre / SDK |
|---|---|---|---|---|
| A | 0/3 | 0/3 | 0/3 | não / não / não |
| B | 1/3 | 0/3 | 0/3 | não / sim / sim |

B perdeu o acerto em chain nas duas revisões. Em offset, o módulo inicial de B
compilou com nome diferente do pedido. O replay posterior que conserva fontes
válidas e revisa apenas as rejeitadas preservou chain e manteve o erro de nome.
O replay reutiliza as mesmas respostas. Este ensaio cobre uma família, uma
tentativa inicial e uma revisão por modalidade. A seleção de ferramentas foi
automática pelo script. A comparação de uso autônomo via MCP segue aberta.

Os tempos em segundos somam inferência e, na modalidade SDK, a validação da
primeira resposta. Os tokens incluem a primeira tentativa em cada acumulado.
A carga dos pesos e a correção final ficam fora da medição. Os arquivos
[de A](benchmarks/ai_sdk/paired-A.json) e [de B](benchmarks/ai_sdk/paired-B.json)
incluem respostas, uso e diagnósticos. A [pontuação](benchmarks/ai_sdk/paired-results.json)
pode ser reproduzida na raiz com o ambiente do piloto.

    python benchmarks/ai_sdk/paired.py target/debug/ailig-ai-sdk grade benchmarks/ai_sdk/paired-A.json benchmarks/ai_sdk/paired-B.json

Para repetir a coleta use a cópia de collect.mjs no diretório temporário com
playwright-core 1.66.1 e @wllama/wllama 4.1.0. Repita com B e seus pesos.
No Windows acrescente .exe ao nome do binário.

    python benchmarks/ai_sdk/paired.py target/debug/ailig-ai-sdk collect CAMINHO_COLETOR CAMINHO_EDGE CAMINHO_GGUF A > nova-A.json

### Participação do GPT-6.2-Sol no SDK-5

C identifica gpt-6.2-sol via codex-cli 0.180.0-alpha.5.1 com login ChatGPT.
A coleta sobre c33da2d usou 15 sessões efêmeras em diretórios temporários
vazios, com leitura de memórias, busca e subagentes desativados. O adaptador
exige uma resposta direta por sessão. Os prompts incluem o exemplo do piloto.
As revisões recebem a resposta inicial e a modalidade sdk inclui o JSON do
validador. O organizador conhece os gabaritos e a associação dos IDs. Os casos
já eram públicos. A execução usa as configurações de amostragem do serviço.
O maior consumo de saída observado foi 58 tokens. O contexto e os tokens do
CLI incluem instruções de sistema próprias. Tempos incluem inicialização e rede.

C acertou 2/2 módulos do piloto e 3/3 da rodada pareada na primeira tentativa.
As duas revisões preservaram 3/3. C respondeu ABSTAIN nas duas tarefas
incompletas e nas duas revisões da tarefa missing. O acerto inicial máximo
limita a medição de ganhos por revisão. A coleta independente segue pendente.

Com Python 3.12, cliente instalado, login ativo no Codex CLI e o binário
compilado, use os comandos abaixo na raiz. Acrescente .exe no Windows.
Os comandos de coleta usam a conta ativa. A pontuação usa as respostas salvas.

    python benchmarks/ai_sdk/codex_model.py target/debug/ailig-ai-sdk C pilot > nova-C.json
    python benchmarks/ai_sdk/codex_model.py target/debug/ailig-ai-sdk C paired > nova-pareada-C.json
    python benchmarks/ai_sdk/pilot.py target/debug/ailig-ai-sdk benchmarks/ai_sdk/A.json benchmarks/ai_sdk/B.json benchmarks/ai_sdk/C.json
    python benchmarks/ai_sdk/paired.py target/debug/ailig-ai-sdk grade benchmarks/ai_sdk/paired-A.json benchmarks/ai_sdk/paired-B.json benchmarks/ai_sdk/paired-C.json

### Protocolo SDK-5 para a amostra de 120 tarefas

Fixamos 100 módulos em cinco famílias de 20 e 20 pedidos com literal ausente.
A coleta termina com uma resposta por tarefa, independentemente da pontuação.
Cada sessão recebe o exemplo anterior e as regras de comparação e seleção.
O validador confere identidade canônica com a referência. O caso incompleto
exige ABSTAIN. O relatório calcula o intervalo de Wilson de 95% para cada
proporção. Com 100 módulos, a meia largura máxima é de aproximadamente 9,6
pontos percentuais sob o modelo binomial. As variantes compartilham estruturas
e o intervalo serve de referência descritiva para este conjunto de desenvolvimento.
O digest do corpus antes da coleta é af5350574c828eef339443a0939e996daf8ab6c5b70aca5e73534e1795415735.

## 2027-01-01 — Prontidão experimental do SDK

O desenvolvimento autônomo no repositório AILIG-SDK (passos 1–9 de `DEVELOPMENT.md`) está concluído no escopo documentado.

### O que está pronto para uso experimental local

- Adaptador JSON Rust + cliente Python para `capabilities` e `check` (read-only).
- Servidor MCP stdio com as mesmas ferramentas (e execução/workspace somente com opt-in explícito do operador).
- Supervisor de execução pura com limites de recursos e autorização obrigatória.
- Workspace transacional SQLite para propostas de patch (commit/rollback fora do MCP).
- Documentação bilíngue, quickstart, presets de Budget, checklist de reprodução e testes de edge cases que não exigem o núcleo.

### O que permanece bloqueado ou pendente

- Reprodução independente por terceiros da amostra de 120 tarefas e dos pilotos com modelos.
- Revisão de segurança e gates de distribuição do projeto AILIG (não alterados neste repositório).
- Qualquer expansão que exija mudanças na API pública do núcleo AILIG (requer permissão explícita).
- Empacotamento público (PyPI) e suporte a plataformas além de Linux/Windows x86-64.

O SDK continua experimental. Não há alegação de prontidão para produção nem de substituição do núcleo AILIG.
