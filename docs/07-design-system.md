# Design System "Órbita" — Marketing assistido por IA

> **Órbita** é o nome de produto proposto para a plataforma multicliente. O motor de agentes já
> existente (`prompt-mestre.md` + `.claude/agents/`) é o kernel; Órbita é a interface humana desse
> kernel — onde o cliente lê o diagnóstico, aprova ou recusa a ação e audita o que foi feito.
> Arquivo de tokens executável: [`design/tokens.css`](../design/tokens.css).

---

## 1. Por que existe uma interface (e não só relatórios em texto)

Três regras do projeto só se cumprem de verdade quando há tela:

| Regra do sistema | O que a tela precisa resolver |
|---|---|
| Nível 2 e 3 de aprovação exigem revisão humana | Uma **fila de aprovações** com contexto suficiente para decidir em segundos, não um e-mail com um bloco de texto |
| "Log completo de toda ação: o quê, quando, por quê e qual dado gerou a decisão" | Uma **trilha de auditoria** navegável, ligada ao dado que originou cada decisão |
| Prioridade de KPI 1→7 (Conversão soberana, vaidade por último) | Uma **hierarquia visual** que torne fisicamente difícil confundir alcance com resultado |

A interface não é um enfeite da automação: é o lugar onde a governança acontece.

## 2. Direção visual: painel de instrumentos

O negócio-piloto voa drones; o sistema opera em "modos" (Copiloto → Semi-automático → Autopilot com
guardrails). A linguagem visual vem daí — **cockpit**, não SaaS genérico:

- **Anunciadores de cor.** Aviação usa verde (advisório), âmbar (atenção) e vermelho (alerta). Esse
  código mapeia 1:1 nos três níveis de aprovação, e por isso essas três cores são **semânticas
  travadas**: nenhum cliente white-label pode reatribuí-las à sua marca.
- **Números como telemetria.** Toda métrica usa fonte monoespaçada com `tabular-nums`, para que
  colunas de valores fiquem alinhadas e comparáveis — leitura de instrumento, não de texto.
- **Densidade alta, ornamento baixo.** Painéis retangulares, traço fino, raio pequeno. O que brilha
  na tela é o dado e o estado, nunca o container.
- **Dark-first.** O console opera em escuro; o tema claro existe para relatório, apresentação e
  impressão. Ambos são projetados, nenhum é inversão automática do outro.

## 3. Tokens

### Cor

| Papel | Token | Claro | Escuro |
|---|---|---|---|
| Fundo da aplicação | `--ob-bg` | `#EDF1F3` | `#0B1014` |
| Painel | `--ob-surface` | `#FFFFFF` | `#121A20` |
| Painel recuado | `--ob-surface-2` | `#F4F7F8` | `#18232B` |
| Traço | `--ob-line` | `#DAE2E6` | `#23323C` |
| Texto primário | `--ob-text` | `#0E1A20` | `#E4EDF1` |
| Texto secundário | `--ob-text-2` | `#4A5D67` | `#9CB0BA` |
| **Nível 1 — Automático** | `--ob-advisory` | `#2F7D4F` | `#4FB477` |
| **Nível 2 — Aprovação** | `--ob-caution` | `#A87008` | `#E2A32B` |
| **Nível 3 — Obrigatório aprovar** | `--ob-warning` | `#B23A2C` | `#E05A4B` |
| Marca do cliente (white-label) | `--ob-accent` | `#0B8DA3` | `#35C9DE` |

Os neutros têm viés frio (azul-esverdeado) para conversar com o acento HUD — não são cinzas puros.

### Tipografia

| Papel | Família | Uso |
|---|---|---|
| Display | **Archivo** (700/600) | Títulos, nomes de tela, números-herói |
| Texto | **Barlow** (400/500/600) | Corpo, rótulos de interface, tabelas |
| Dados | **IBM Plex Mono** (400/500) | Métricas, IDs de campanha, timestamps, deltas |

Rótulos em caixa alta usam `--ob-size-label` (11px) com `letter-spacing: .09em`. Texto corrido nunca
passa de ~65 caracteres por linha.

### Espaçamento, raio, elevação

Base 4px: `4 · 8 · 12 · 16 · 24 · 32 · 48 · 64`. Raio: `4` (chips/inputs), `8` (cards/painéis),
`14` (molduras e modais). Três níveis de sombra — sombra é sempre estado (flutuando/aberto), nunca
decoração.

## 4. Componentes-assinatura

Oito componentes carregam a identidade do produto. O resto do kit é convencional de propósito.

**1. Selo de nível de aprovação** — chip com a cor de anunciador + o número do nível. Aparece em toda
ação proposta, sem exceção. O nível 3 nunca perde a cor de alerta, mesmo em Autopilot.

**2. Indicador de modo de autonomia** — medidor de 4 passos preenchidos (Pré-copiloto → Copiloto →
Semi-automático → Autopilot). O estado é codificado na **forma** (passos preenchidos), não só na cor,
e vem sempre acompanhado do teto de gasto vigente — os dois nunca aparecem separados.

**3. Tile de KPI com camada de prioridade** — o tamanho do tile é derivado da prioridade do KPI, não
da preferência de layout. Conversão e CPA/CPL ocupam tiles grandes; alcance, engajamento e
visualizações vivem num grupo compacto rotulado **"Indicadores de exposição — não decidem campanha"**.
A regra 5 do sistema vira restrição de layout.

**4. Cartão de decisão** — renderiza o Formato de Decisão Padrão (Diagnóstico, Estratégia, Ação,
Orçamento, Público, Criativo, CTA, KPI principal, Risco, Próximo passo) com os campos financeiros em
destaque e o agente de origem carimbado no topo.

**5. VIDEO SCORE** — nota final grande, notas técnica e de marketing lado a lado, e as 10 barras de
critério separadas em dois blocos (1–3 técnico, 4–10 comercial). Quando o material recebido foi só
descrição ou roteiro, o componente entra em **estado de material insuficiente** e as barras não são
renderizadas — nunca há nota fabricada na tela.

**6. Trilha do ciclo de agentes** — linha do tempo horizontal Analista → Video Analyzer → Gerente →
Diretor/CMO → Execução, com o dado de origem clicável em cada passo. É a materialização do requisito
de log auditável.

**7. Estado de dados insuficientes** — estado de primeira classe do design system, com tratamento
próprio (traço tracejado, rótulo explícito do que falta). Não é vazio nem erro: é uma resposta válida
do sistema, e precisa parecer intencional.

**8. Órbita Chat** — painel global (botão flutuante + drawer), disponível em cima de qualquer uma
das 5 telas do console, não como uma 6ª tela nem como substituto de nenhuma delas. É a marca
voltada ao usuário; o motor por trás dele é o Conselho (`conselho/`) — a mesma relação de
"produto vs. kernel" descrita em `08-expansao-multicliente.md`. Por isso o próprio chat se
apresenta ("por trás do Órbita Chat está o Conselho...") antes de qualquer pergunta, com uma
legenda dos 5 conselheiros + veredicto, em vez de assumir que quem abre já sabe o que é isso.
A marca do Órbita Chat é `design/orbita-mark.svg` — uma esfera com 5 órbitas coloridas, uma por
conselheiro, cada uma com um pequeno satélite/ícone (espada = Contrário, microscópio = Primeiros
Princípios, foguete = Expansionista, olho = Outsider, raio = Executor). Usada no botão flutuante,
no cabeçalho do drawer e como favicon da aplicação — arquivo único, referenciado nos três lugares
via `/design/orbita-mark.svg`, sem duplicar o SVG.

Renderiza a resposta no mesmo formato do protocolo real (`prompts/conselho-protocolo.md`): um
cartão por conselheiro — Contrário, Primeiros Princípios, Expansionista, Outsider, Executor — mais um
cartão de Veredicto com tratamento visual distinto (cor `--advisory`, a mesma do nível "Automático",
por ser a síntese já processada). No protótipo estático (`design/prototipo-orbita.html`) o conteúdo é
um exemplo fixo; na aplicação real (`app/`) ele chama a API do Gemini de verdade quando configurada,
com fallback honesto (rotulado) para exemplo quando não está — nunca finge uma capacidade que não existe.

## 5. Regras de acessibilidade e escrita

- Contraste mínimo 4.5:1 para texto e 3:1 para bordas de estado, verificado nos dois temas.
- Cor nunca é o único portador de significado: todo estado tem rótulo textual e/ou forma.
- Foco de teclado sempre visível (anel de 2px no acento).
- `prefers-reduced-motion` desliga transições e animações de entrada.
- Microcopy no idioma do operador: "Aprovar e executar", "Recusar com justificativa", "Aguardando
  aprovação do responsável". Botão diz exatamente o que acontece; a confirmação repete o verbo.
