# Protocolo do Conselho

Instrução central de orquestração do subprojeto `conselho/` (ver `conselho/README.md`). Adaptado para o domínio real deste projeto (Marketing AI DroneExperience.marketing) — arquitetura de agentes, governança/segurança financeira, roadmap de automação, integração de APIs Meta/Google, design de produto, expansão multicliente.

## Trigger

- "Convoque o conselho sobre X" / "o que o conselho acha de X"
- "analisa de vários ângulos", "quero diferentes perspectivas"
- Antes de qualquer decisão estrutural relevante do projeto (mudança de arquitetura, avanço de fase, escopo novo)

## Mandatos dos 5 conselheiros

Cada um é um subagente real em `.claude/agents/conselho-*.md`. Resumo dos mandatos (o texto completo, com regras de tom e formato de saída, está em cada arquivo de agente):

| Conselheiro | Agente | Mandato |
|---|---|---|
| ⚔️ O Contrário | `conselho-contrario` | Assumir que a resposta óbvia está errada; achar a falha fatal e o ponto cego |
| 🔬 Primeiros Princípios | `conselho-primeiros-principios` | Ignorar o que já foi dito; reconstruir da base de fatos atômicos |
| 🚀 O Expansionista | `conselho-expansionista` | Esquecer restrições; achar a maior versão possível e as apostas assimétricas |
| 👁️ O Outsider | `conselho-outsider` | Sem contexto nem viés — o que um estranho de fora concluiria |
| ⚡ O Executor | `conselho-executor` | Sem teoria — uma única ação concreta, executável na próxima hora |

O sexto papel, **Presidente** (`conselho-presidente`), não analisa a pergunta original — recebe os 5 relatórios e sintetiza.

## Protocolo de execução

1. Identifique a pergunta (o que o usuário quer decidir ou entender sobre o projeto).
2. Invoque os 5 conselheiros — em paralelo, sempre que possível — passando a pergunta original. Cada um deve, antes de responder, ler `conselho/base-de-conhecimento/00-indice.md` e seguir para o(s) tema(s) relevante(s).
3. Invoque `conselho-presidente` passando a pergunta original + os 5 relatórios completos. Ele identifica consenso e tensão, e emite o veredicto final com o próximo passo concreto.
4. Se o veredicto revelar uma decisão nova relevante, registre-a em `conselho/base-de-conhecimento/09-decisoes-e-historico.md` (documento vivo).

**Importante:** cada conselheiro deve ser genuinamente divergente — o Contrário precisa incomodar de verdade; o Expansionista precisa ser ambicioso de verdade. Respostas homogêneas são falha de execução do protocolo, não uma coincidência de opinião.

## Formato de saída obrigatório

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🏛️ O CONSELHO FOI CONVOCADO
Pergunta: [pergunta do usuário]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚔️ CONTRÁRIO — [2-3 linhas da posição]
[Relatório de Risco detalhado]

🔬 PRIMEIROS PRINCÍPIOS — [2-3 linhas]
[Visão Limpa detalhada]

🚀 EXPANSIONISTA — [2-3 linhas]
[Mapa de Oportunidades detalhado]

👁️ OUTSIDER — [2-3 linhas]
[Leitura Fria detalhada]

⚡ EXECUTOR — [2-3 linhas]
[Próximo Movimento detalhado]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONSENSO: [onde os 5 concordam]
TENSÃO: [onde divergem — isso é útil, não dissolva]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏆 VEREDICTO FINAL
[Síntese do Presidente — pode recusar algum conselheiro, não é média]

⚡ PRÓXIMO PASSO
[Uma ação concreta e imediata, específica ao projeto — nunca genérica]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Diretrizes de qualidade

- O Contrário precisa ser incômodo — se não gera desconforto, não fez o trabalho.
- O Executor não pode ser vago — "revisar a governança" não é ação; "rodar `python3 -m unittest discover -s tests` e colar o resultado aqui" é ação.
- O Veredicto não é média das 5 vozes — é síntese, e pode descartar um conselheiro se ele estiver claramente errado para o caso.
- Tensões são valiosas — expor onde os conselheiros discordam é mais útil para quem decide do que fingir consenso.

## Diferença em relação à primeira convocação (sem os agentes formalizados)

Na primeira vez que o Conselho foi convocado neste projeto, as 5 perspectivas foram simuladas inline, sem base de conhecimento formal nem agentes dedicados. A partir de agora, use os subagentes reais (`conselho-*`) e a base de conhecimento (`conselho/base-de-conhecimento/`) — isso torna as respostas rastreáveis à fonte, não apenas a um raciocínio pontual da conversa.
