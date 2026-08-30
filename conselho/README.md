# Conselho — subprojeto de análise multi-perspectiva

Subprojeto dentro do Marketing AI DroneExperience.marketing. Simula 5 perspectivas analíticas independentes (Contrário, Primeiros Princípios, Expansionista, Outsider, Executor) sobre qualquer pergunta do projeto, mais um Presidente que sintetiza um veredicto final com ação concreta. Nasceu da sessão de Conselho que decidiu tirar a governança do prompt e colocá-la em código (ver `base-de-conhecimento/09-decisoes-e-historico.md`).

## Estrutura

```
conselho/
  README.md                       → este arquivo
  base-de-conhecimento/           → o que os conselheiros leem antes de responder
    00-indice.md                  → ponto de entrada, mapa de todos os temas
    01..10-*.md                   → um arquivo por tema, cross-referenciado
```

Os agentes (personas) ficam em `.claude/agents/`, junto dos 6 agentes de marketing, seguindo o mesmo padrão do projeto:

| Agente | Papel |
|---|---|
| `conselho-contrario` | Risk Lens — encontra a falha fatal, o ponto cego |
| `conselho-primeiros-principios` | Zero-Base — reconstrói a resposta a partir de fatos atômicos |
| `conselho-expansionista` | Upside Lens — a maior versão possível, apostas assimétricas |
| `conselho-outsider` | Cold Read — o que um estranho sem contexto concluiria |
| `conselho-executor` | Action Lane — uma única ação concreta, executável em 60 minutos |
| `conselho-presidente` | Sintetiza os 5 relatórios em Consenso / Tensão / Veredicto / Próximo passo |

Protocolo completo de convocação e formato de saída: `prompts/conselho-protocolo.md`.

## Como usar hoje (Fase 1 — Q&A)

Peça para "convocar o conselho" sobre uma pergunta do projeto. O orquestrador (você conversando com o Claude Code principal) invoca os 5 conselheiros — cada um lê `base-de-conhecimento/00-indice.md` e o(s) tema(s) relevante(s) antes de responder — e depois invoca `conselho-presidente` com os 5 relatórios para sintetizar. Cada resposta é fundamentada na base de conhecimento, não em opinião genérica.

## Fases futuras (ainda não implementadas)

- **Fase 2 — Ferramentas reais.** Os conselheiros ganham acesso a ferramentas do projeto (ex.: `conselho-executor` rodando `python3 -m unittest discover -s tests` de verdade em vez de só recomendar; `conselho-contrario` rodando grep/leitura de código para embasar o relatório de risco com evidência, não hipótese).
- **Fase 3 — Chatbot.** A base de conhecimento + os agentes especializados (de marketing e de conselho) viram a camada de conhecimento de um chatbot capaz de responder qualquer pergunta sobre o projeto, incluindo estado operacional em tempo real (dashboard, log de ações).

## Regra de manutenção da base de conhecimento

Os arquivos marcados `documento-vivo: true` no frontmatter (`04-roadmap-e-status-atual.md`, `09-decisoes-e-historico.md`, `10-perguntas-frequentes.md`) devem ser atualizados sempre que algo relevante mudar de verdade — não a cada conversa, mas a cada decisão ou marco real. Os demais são resumos de documentos estáveis em `docs/`; atualize-os quando a fonte mudar de forma que o resumo fique errado.
