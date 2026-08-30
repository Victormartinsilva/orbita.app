# Expansão multicliente — de projeto único a produto

> A Drone Experience é o **cliente-piloto**, não o produto. Este documento define o que precisa ser
> separado para que o mesmo motor atenda o segundo, o décimo e o quinquagésimo cliente sem
> reescrever agentes. Interface e linguagem visual: [`07-design-system.md`](07-design-system.md).

---

## 1. Diagnóstico do estado atual

O sistema hoje é excelente como projeto e **não é replicável como está**. O motivo é mecânico: o
conhecimento do cliente está fundido dentro dos prompts dos agentes.

| Camada | Onde vive hoje | Replicável? |
|---|---|---|
| 10 regras do sistema | `prompts/prompt-mestre.md` | Sim — é invariante |
| Prioridade de KPI 1→7 | `docs/04-kpis-e-seguranca.md` | Sim — é invariante |
| 3 níveis de aprovação + governança | `docs/04-kpis-e-seguranca.md` | Sim — é invariante |
| Modelo de fases de autonomia | `docs/03-roadmap-fases.md` | Sim — é invariante |
| Critérios do VIDEO SCORE | `.claude/agents/video-analyzer.md` | Estrutura sim, **pesos não** |
| Nicho, oferta, praça, vocabulário | Espalhado nos 6 agentes (≈15 menções a "Drone Experience") | **Não** — precisa sair dos prompts |
| Metas, teto de gasto, CPL alvo | Texto corrido nos documentos | **Não** — precisa virar dado |

**Conclusão:** a expansão não exige um sistema novo. Exige uma separação — **Kernel** (igual para
todos) e **Client Pack** (o que muda por cliente).

> **Status:** a separação já tem uma primeira implementação real, não só o desenho abaixo. O módulo
> `governance/` (Kernel: regras e níveis de aprovação, em `config/governance.yaml`) lê os tetos de
> gasto do Client Pack (`client_packs/drone-experience/metas.yaml`) em vez de tê-los hardcoded —
> é o primeiro pedaço do sistema que já prova a arquitetura Kernel + Client Pack funcionando, não
> apenas descrita. `cliente.yaml` também existe com os campos de identidade do cliente. O restante
> (agentes com prompt parametrizado, `pesos-video.yaml`, `marca.css`) segue como descrito abaixo,
> ainda não implementado.

## 2. A arquitetura de expansão: Kernel + Client Pack

```
  KERNEL (versionado, um só)                CLIENT PACK (um por cliente)
  ├── 10 regras do sistema                  ├── cliente.yaml     <- nicho, praça, ICP, vocabulário
  ├── prioridade de KPI 1→7                 ├── ofertas.yaml     <- pacotes, ticket, margem
  ├── 3 níveis de aprovação                 ├── metas.yaml       <- CPL alvo, ROAS mínimo, teto
  ├── fases de autonomia                    ├── publicos.yaml    <- personalizados, lookalikes
  ├── formato de decisão padrão             ├── criativos/       <- acervo + histórico de score
  ├── 6 agentes (prompts parametrizados)    ├── pesos-video.yaml <- pesos do VIDEO SCORE do vertical
  └── design system Órbita                  └── marca.css        <- --ob-accent + logo
```

Os agentes deixam de dizer "a Drone Experience atende hotéis, restaurantes e academias com vídeos de drone" e passam a dizer
"o cliente vende `{{oferta_principal}}` em `{{praca}}`, com ticket médio `{{ticket}}`". O texto do
prompt fica idêntico entre clientes; só o pacote injetado muda.

**Regra de ouro da separação:** se um cliente pede uma mudança que exige editar o Kernel, ou é uma
melhoria que vale para todos (entra no Kernel, versionada), ou é especificidade dele (entra no Client
Pack). Nunca existe um fork por cliente — fork é o que mata a margem da operação.

## 3. O que muda de verdade por vertical

Só três coisas variam entre uma agência de conteúdo multi-nicho como a Drone Experience, uma
clínica de estética e uma concessionária. O resto é o mesmo motor.

| Dimensão | O que varia | Exemplo |
|---|---|---|
| **Pesos do VIDEO SCORE** | O peso relativo dos 10 critérios | Agência de conteúdo/Reels multi-nicho: Gancho e Retenção pesam alto (formato curto precisa prender atenção nos 3 primeiros segundos). Serviço local de alto ticket: Oferta e CTA pesam alto, Viral quase zero |
| **Balanço de canal** | Criar demanda × capturar demanda | Portfólio forte em Reels + prova social via clientes reais pende para Meta. Serviço de intenção declarada (busca ativa por "agência de vídeo [cidade]") pende para Google |
| **Definição de conversão** | O evento que "paga a conta" | Orçamento solicitado/fechado · lead qualificado · mensagem no WhatsApp · agendamento |

Verticais adjacentes de menor atrito para os próximos clientes, em ordem: **outras agências de
marketing/produção audiovisual** (mesmo motor, praticamente zero adaptação) → **os próprios nichos
que a Drone Experience já atende como cliente final** (hotelaria, alimentação, fitness, imobiliário
— se o produto passar a vender direto para esses lojistas, não só para a agência) → **saúde e
estética** (atenção: categoria com restrição de anúncio na Meta, exige checagem de política mais
rígida) → **educação e cursos**.

## 4. Como o produto é vendido

Três formatos, do mais simples ao mais escalável. Não são degraus obrigatórios — são modelos de
negócio distintos, e a escolha determina quanto da operação precisa virar software.

| Formato | O que o cliente recebe | Esforço por cliente | Quando faz sentido |
|---|---|---|---|
| **Serviço assistido** | Você opera o Órbita; o cliente recebe relatório e aprova por WhatsApp/e-mail | Alto (horas suas por cliente) | Clientes 1–5, enquanto o Client Pack está sendo validado |
| **Console white-label** | O cliente acessa o Órbita com a marca dele, aprova na fila e audita sozinho | Médio (setup + acompanhamento) | Clientes 5–30, quando o onboarding já é repetível |
| **Licença para agência** | Uma agência opera N contas dentro de um único Órbita | Baixo por conta final | Quando o portfólio de uma agência entra inteiro |

O console multicliente (primeira tela do protótipo) é o que torna os formatos 2 e 3 possíveis: um
operador acompanha o gasto contra o teto, o modo de autonomia e os alertas de todas as contas em uma
tela só.

## 5. Onboarding padronizado de cliente novo

A meta operacional é **um cliente novo em 5 dias úteis**, com o mesmo rigor de governança do piloto.
As fases 1–4 do roadmap original viram um checklist repetível:

| Dia | Etapa | Entregável |
|---|---|---|
| 1 | Acessos (Business Manager, conta de anúncios, GBP) + assinatura do teto de gasto | Conexão ativa em modo leitura |
| 2 | Preenchimento do Client Pack (oferta, ICP, metas, conversão que conta) | `cliente.yaml`, `ofertas.yaml`, `metas.yaml` |
| 3 | Importação de histórico e baseline | Primeiro relatório de baseline |
| 4 | VIDEO SCORE do acervo existente com os pesos do vertical | Acervo ranqueado, criativos aptos identificados |
| 5 | Ativação do modo Copiloto + marca aplicada no console | Primeira fila de aprovações rodando |

**Trava não negociável:** todo cliente novo começa em **Copiloto**, sem exceção, mesmo que a operação
já tenha dezenas de contas maduras. A maturidade do sistema não transfere maturidade para a conta de
anúncios do cliente — é ela que está no período de confiança da Meta, não a sua.

## 6. Economia da operação

O custo incremental por cliente continua sendo a camada de automação (dezenas a poucas centenas de
reais/mês, conforme o porte — ver `01-estudo-viabilidade.md`), e não escala linearmente: prompt
caching e Client Packs compartilhando o mesmo Kernel derrubam o custo marginal do enésimo cliente.

O que **não** escala sozinho, e é o gargalo real da expansão, é o tempo humano em três pontos:
aprovação de ações de nível 2 e 3, curadoria de criativos, e relacionamento. É exatamente esse tempo
que o console precisa comprimir — daí a fila de aprovações ser a tela mais trabalhada do protótipo,
e não o dashboard.

## 7. Riscos da expansão

| Risco | Mitigação |
|---|---|
| Fork de prompts por cliente corrói a margem | Kernel versionado + proibição de fork; especificidade só via Client Pack |
| Vazamento de dado entre clientes | Isolamento por Client Pack, credenciais por conta, nenhum contexto compartilhado entre sessões de clientes distintos |
| Um erro de regra se propaga para N contas | Deploy escalonado de mudança de Kernel (canário em 1 conta antes de todas) + limite de mudanças por dia por conta |
| Promessa de resultado antes de histórico | Vender diagnóstico, governança e tempo economizado — nunca ROAS garantido no primeiro mês |
| Categoria com restrição de anúncio (saúde, crédito, emprego) | Checagem de categoria especial no onboarding, antes de aceitar o cliente |

## 8. Próximas decisões (pendentes)

1. **Formato de venda** para os clientes 2–5: serviço assistido ou já white-label?
2. **Vertical do segundo cliente** — repetir o mesmo modelo (outra agência de marketing/produção
   audiovisual, menor atrito, valida o Client Pack) ou testar um vertical distante (valida o Kernel
   de verdade, com mais risco)?
3. **Nome e marca da plataforma** — "Órbita" é uma proposta deste documento, não uma decisão.
4. **Quem opera a fila de aprovações** no modelo white-label: o cliente ou você em nome dele?
