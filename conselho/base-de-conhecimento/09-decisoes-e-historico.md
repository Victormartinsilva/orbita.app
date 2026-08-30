---
tema: decisoes-e-historico
documento-vivo: true
---

# Decisões e histórico

Registro cronológico do que foi decidido e por quê. **Documento vivo**: toda decisão relevante nova (não todo commit, não todo detalhe — decisão de verdade) deve virar uma entrada aqui, mais recente no topo. Isso é a memória de longo prazo do projeto — o `conselho-executor` e o `conselho-primeiros-principios` devem consultar isto antes de recomendar algo que talvez já tenha sido decidido e descartado antes.

## 2026-08-30 — Revisão de código encontra e corrige furo real no guardrail

Revisão de código (`governance/`, `app/`, `tests/`, `design/`) encontrou 7 problemas reais,
2 deles sérios: (1) `avaliar_acao()` não validava `valor` negativo — uma ação com valor
negativo passava como "permitida" e *subtraía* do gasto acumulado, abrindo espaço artificial
de teto para uma ação futura estourar sem ser bloqueada; (2) o endpoint real
(`app/routers/governanca.py`) sempre chamava o guardrail com `mudancas_automaticas_hoje=0`
fixo — o limite de velocidade de mudanças automáticas (`limite_mudancas_automaticas_por_dia`
em `config/governance.yaml`) nunca era aplicado de verdade em produção, apesar de estar testado
e funcionando isoladamente em `governance/`. Também corrigido: falta de trava contra corrida
entre requisições concorrentes (lock adicionado), bug de renderização (CPL = 0 aparecia como
"—" no portfólio), e as 5 chamadas ao Gemini no Órbita Chat passaram a rodar em paralelo em vez
de sequenciais (latência ~5x menor).

**Lição:** um módulo bem testado isoladamente (`governance/`, 12 testes passando) ainda pode
ter o furo real na camada que o *chama* (`app/routers/`), que não tinha nenhum teste de
integração — os 12 testes de unidade davam falsa confiança de que o guardrail "funcionava",
mas nunca testaram a fiação real do endpoint. `tests/` agora tem 14 testes, incluindo os dois
casos de regressão; testes de integração real do FastAPI ficaram fora de escopo desta correção
(exigiria adicionar `httpx` como dependência de teste).

## 2026-08-30 — Correção do modelo de negócio real da Drone Experience (achado crítico)

Um mapeamento manual do Instagram real do cliente (@droneexperience.marketing, ver
`client_packs/drone-experience/conhecimento-instagram.md`) revelou que a premissa usada em
todo o projeto até aqui estava **errada**: a Drone Experience não vende passeios/experiências
de drone a turistas (B2C) — é uma **agência de marketing audiovisual multi-nicho (B2B)** que
produz vídeos com drone, Reels e gerencia Meta Ads *para outros negócios* (27 clientes reais
identificados: hotéis-fazenda, restaurantes, academias, pet shops, imobiliárias, barbearias,
espaços de eventos, construtoras). O nome "Drone Experience" levou à leitura errada do
briefing original.

Corrigido em todo o projeto: `client_packs/drone-experience/cliente.yaml` (identidade real),
`docs/01-estudo-viabilidade.md` (seção 7 reescrita), `docs/03-roadmap-fases.md` (Fase 3),
`docs/08-expansao-multicliente.md` (lógica de vertical adjacente), `CLAUDE.md`,
`prompts/prompt-mestre.md`, os 6 agentes de marketing (especialmente `google-ads.md`, que tinha
exemplos de busca do tipo "passeio de drone perto de mim" — trocados por exemplos B2B reais),
`templates/motor-orcamento.md`, `design/prototipo-orbita.html` e os arquivos correspondentes
desta base de conhecimento. Testes de `governance/` e o app real revalidados depois da correção
— nada quebrou.

**Lição para não repetir:** o nome de um cliente não é dado suficiente para inferir o modelo de
negócio — vale mapear a presença pública real (Instagram, site) antes de fixar hipóteses em
múltiplos arquivos.

## 2026-08-30 — Órbita Chat ganha conhecimento de negócio real + config/.env criado

`app/services/conselho.py` passou a injetar, em toda chamada ao Gemini, também o Client Pack
completo do cliente ativo (`client_packs/drone-experience/*.yaml` e `*.md` — identidade, metas
e o mapeamento real do Instagram), além da base de conhecimento do projeto já existente. O
Órbita Chat agora responde tanto sobre a arquitetura do projeto quanto sobre o negócio real da
Drone Experience (nichos, tom de voz, clientes). `config/.env` foi criado a partir do molde
(`config/.env.example`) com placeholders apenas — nenhuma chave real foi inserida por mim; o
usuário preenche localmente, nunca colando a chave de volta no chat.

## 2026-08-30 — Reformulação visual da aplicação real: sidebar retrátil, topbar rica, Órbita Chat

Depois da primeira versão funcional, o design foi reavaliado para ficar à altura do padrão já
definido em `docs/07-design-system.md` (que tinha ficado mais rico que a execução inicial do
app). Mudanças:
- **Sidebar retrátil com ícones**: cada item de navegação ganhou um ícone monoline; um botão no
  rodapé da sidebar recolhe/expande (persistido em `localStorage`), liberando espaço para o
  conteúdo principal — decisão explícita após avaliar que 5 itens com texto ocupavam espaço
  desproporcional ao valor que entregavam sempre visíveis.
- **Topbar com contexto real**: chip de "modo de autonomia" (medidor de 4 passos, sem usar as
  cores de aprovação — os dois sistemas continuam visualmente separados, como já registrado em
  `03-governanca-e-seguranca.md`) e chip do cliente ativo.
- **Estados vazios e card de decisão do guardrail** ganharam ícone e hierarquia mais clara,
  mantendo a regra de nunca fabricar dado.
- **Renomeação para o usuário final**: o chat deixou de se apresentar como "Conselho" e passou a
  se chamar **Órbita Chat** — a mesma relação produto/motor de `08-expansao-multicliente.md`
  (Órbita é o produto; Conselho é o motor por trás). O drawer agora abre com uma legenda
  explicando os 5 conselheiros + veredicto antes de qualquer pergunta, em vez de assumir que
  quem abre já sabe o que é isso.

## 2026-08-30 — Sidebar duplicada e não-funcional corrigida na aplicação real

Ao rodar `app/` pela primeira vez, o usuário identificou que cada uma das 5 telas tinha sua
própria cópia estática da barra lateral (Portfólio/Aprovações/Auditoria), copiada do protótipo,
sem nenhuma função — cliques nela não faziam nada, e a navegação real acontecia só pela barra
de abas do topo. Corrigido: agora existe um único `.console` com uma sidebar real (a mesma
lógica de troca de tela do topo foi movida para ela), sem duplicação por tela. Lição para
não repetir: elementos "decorativos" copiados de um protótipo estático viram bug de UX assim
que a aplicação é real e alguém tenta interagir com eles — revisar isso deveria fazer parte de
qualquer conversão futura de mock para app funcional.

## 2026-08-30 — Aplicação real construída (FastAPI) antes da Fase 1

Decisão: construir a aplicação real (`app/`) — não mais protótipo estático — antes de iniciar
a Fase 1 (conexão de APIs reais), para já ter interface e backend prontos quando o dado real
chegar. Stack: FastAPI (Python) + frontend estático, reaproveitando `governance/` diretamente.
Chat do Conselho usa Gemini (Google), com fallback honesto para mock quando `GEMINI_API_KEY`
não está configurada. Testado de ponta a ponta (servidor sobe, todos os endpoints respondem,
guardrail real bloqueia/permite corretamente, log de auditoria grava e lê).

**Incidente de segurança durante esta decisão:** o usuário colou 3 chaves de API reais em
texto puro no chat (2 no formato Google `AIzaSy...`, 1 no formato Groq `gsk_...`) ao responder
uma pergunta sobre qual provedor usar. Nenhuma foi gravada em nenhum arquivo. Recomendação
dada e registrada aqui: revogar/rotacionar as três nos respectivos consoles, já que passaram
pelo histórico da conversa — uma chave que passa por um chat não deve ser tratada como segura
para uso, mesmo que o projeto acabe usando outra no lugar dela. Ver `app/README.md`, seção de
configuração do Gemini, para o procedimento correto (gerar chave nova, nunca reaproveitar uma
já exposta).

## 2026-08-30 — Chat do Conselho entra no protótipo Órbita como painel global

Decisão: o chat do Conselho não vira uma 6ª tela nem substitui nenhuma das 5 telas existentes do
console (Console multicliente, Painel do cliente, Fila de aprovações, VIDEO SCORE, Trilha de
auditoria) — vira um painel global (botão flutuante + drawer), acessível de qualquer uma das 5.
Implementado em `design/prototipo-orbita.html` como 8º componente-assinatura (ver
`docs/07-design-system.md`), com conteúdo de exemplo estático — o rodapé do chat declara isso
explicitamente, para não fingir uma capacidade real que ainda não existe (a implementação de
verdade chamaria os 6 subagentes `conselho-*`).

## 2026-08-30 — Criação do subprojeto Conselho + base de conhecimento

O Conselho (5 perspectivas + presidente) foi formalizado como subagentes reais do Claude Code (`.claude/agents/conselho-*.md`), alimentados por esta base de conhecimento, para responder perguntas sobre o projeto. Motivação: ter uma forma estruturada e não-homogênea de decidir prioridades, e registrar essas decisões em um lugar único em vez de espalhadas pela conversa.

## 2026-08-30 — Governança sai do prompt e vira código

Uma sessão de Conselho apontou que o sistema de aprovação em 3 níveis e os tetos de gasto viviam só como instrução de prompt — uma promessa, não uma trava. Decisão: implementar `governance/` (Python, testado, 12 testes passando) como enforcement técnico real, e `client_packs/drone-experience/` como primeira prova da arquitetura Kernel/Client Pack. Trava adicionada ao roadmap: Fase 6 (Semi-automático) não começa sem `metas.yaml` com números reais e os testes passando.

## 2026-08-30 — Revisão do protótipo Órbita (código)

`design/prototipo-orbita.html` tinha bugs reais: faltava `<!DOCTYPE html>`/`<head>`/viewport (quebrava responsividade mobile), cores de série hardcoded em vez de tokens (quebrava white-label/tema), contraste abaixo de 4.5:1 em 6 elementos, ARIA incompleto nas abas. Tudo corrigido diretamente no arquivo.

## 2026-08-29/30 — Colisão de numeração entre sessões paralelas

Duas sessões de Claude Code trabalhando na mesma pasta criaram `docs/05` e `docs/06` com nomes diferentes ao mesmo tempo (uma: conexão de API e checklist; outra: design system e expansão multicliente). Resolvido renumerando os documentos de produto para `07` e `08` e corrigindo todas as referências cruzadas. Decisão implícita: sem controle de versão (git) nesta pasta, colisões como essa são um risco real — ainda não resolvido de forma permanente (ver seção "Riscos em aberto" abaixo).

## 2026-08-29 — Revisão cruzada de consistência corrigiu bugs reais

Destaques: `diretor-cmo.md` tinha uma falha de prompt que permitia à IA se dar autoridade para dispensar aprovação humana em ações de nível "Aprovação" — corrigido. `google-ads.md` classificava qualquer realocação de orçamento como "Obrigatório aprovar", divergindo do resto do sistema — corrigido para "Aprovação" (escalando para "Obrigatório aprovar" só em grande magnitude). Uma alegação numérica errada em `docs/08` ("~30 menções a Drone Experience") foi corrigida para "~15" após contagem real via grep.

## 2026-08-29 — Estrutura inicial construída a partir dos 2 PDFs do cliente

Leitura de `Projeto_Marketing_AI_DroneExperience.pdf` e `Proposta_Automacao_Meta_Ads_Claude.pdf`; construção de `docs/01-04`, os 6 agentes em `.claude/agents/`, `prompts/`, `templates/`, `docs/05-06` (conexão de API e checklist de teste), via subagentes paralelos, com uma revisão de consistência final.

## Riscos em aberto (não resolvidos, para não esquecer)

- **Sem controle de versão (git)** nesta pasta — por pedido explícito do usuário, ainda não foi feito. Risco de colisão entre sessões paralelas continua existindo.
- **Nenhum dado real validou o sistema ainda** — tudo é especificação + infraestrutura de suporte até a Fase 1/2 rodarem com dado real da Drone Experience.

## Relacionados

- [04-roadmap-e-status-atual.md](04-roadmap-e-status-atual.md) — o resumo do "onde estamos" derivado deste histórico
