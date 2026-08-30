---
tema: indice
---

# Índice — Base de Conhecimento do Conselho

Ponto de entrada único da base de conhecimento do projeto **Marketing AI DroneExperience.marketing**. Todo conselheiro (`.claude/agents/conselho-*.md`) deve ler este índice antes de responder qualquer pergunta, e abrir o(s) arquivo(s) de tema relevante(s) para a pergunta feita — não é preciso ler tudo sempre, só o que se aplica.

| # | Tema | Arquivo | Cobre |
|---|---|---|---|
| 1 | Visão geral | [01-visao-geral-do-projeto.md](01-visao-geral-do-projeto.md) | O que é o projeto, para quem, por quê, os dois documentos de origem do cliente |
| 2 | Arquitetura de agentes | [02-arquitetura-de-agentes.md](02-arquitetura-de-agentes.md) | Os 6 agentes de marketing, missão de cada um, como se relacionam |
| 3 | Governança e segurança | [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md) | Prioridade de KPI, 3 níveis de aprovação, enforcement em código |
| 4 | Roadmap e status atual | [04-roadmap-e-status-atual.md](04-roadmap-e-status-atual.md) | As 8 fases do projeto + **onde estamos hoje** (documento vivo — atualizar sempre) |
| 5 | Conexão de APIs e credenciais | [05-conexao-de-apis-e-credenciais.md](05-conexao-de-apis-e-credenciais.md) | Meta/Google, o que falta conectar, estado real das credenciais |
| 6 | Código e testes | [06-codigo-e-testes.md](06-codigo-e-testes.md) | `governance/`, `client_packs/`, `tests/` — o que existe de código de verdade |
| 7 | Design e produto (Órbita) | [07-design-e-produto-orbita.md](07-design-e-produto-orbita.md) | Design system, protótipo navegável, visão de produto |
| 8 | Expansão multicliente | [08-expansao-multicliente.md](08-expansao-multicliente.md) | Arquitetura Kernel + Client Pack |
| 9 | Decisões e histórico | [09-decisoes-e-historico.md](09-decisoes-e-historico.md) | Registro cronológico de decisões relevantes (**documento vivo**) |
| 10 | Perguntas frequentes | [10-perguntas-frequentes.md](10-perguntas-frequentes.md) | Perguntas já respondidas pelo Conselho, para não reabrir debate do zero (**documento vivo**) |

## Mapa visual

[arquitetura-visual.html](arquitetura-visual.html) — página HTML (abrir num navegador) com o
diagrama em camadas de todo o repositório, pasta por pasta com suas conexões reais, e dois
fluxos passo a passo (o guardrail sendo testado de verdade, e uma pergunta no Órbita Chat).
Complementa este índice para quem prefere uma visão visual antes de mergulhar nos temas abaixo.

## Como esta base se relaciona com o resto do projeto

Esta base de conhecimento **não substitui** `docs/01` a `docs/08` — ela é um resumo temático, curto e feito para leitura rápida por agente, que aponta de volta para o documento completo quando o conselheiro precisar de profundidade. Regra de manutenção: quando um documento em `docs/`, `.claude/agents/`, `governance/` ou `client_packs/` mudar de forma relevante, o arquivo de tema correspondente aqui deve ser atualizado — evitar que a base de conhecimento e a fonte real divirjam é mais importante do que mantê-la extensa.

## Regra de resposta

Se a pergunta feita a um conselheiro não for coberta por nenhum tema listado acima, isso deve ser dito explicitamente — "não há informação na base de conhecimento sobre X" — em vez de respondida de forma genérica ou inventada. Isso é a mesma regra 8 do `prompts/prompt-mestre.md` (dado insuficiente se declara, nunca se inventa), aplicada ao próprio Conselho.
