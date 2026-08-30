# Conexão de APIs — Guia Técnico Passo a Passo (Fase 1)

Este guia detalha como conectar, na prática, as cinco fontes de dados exigidas pela Fase 1 do roadmap (`docs/03-roadmap-fases.md`): Instagram (conta comercial), Facebook (Página), Google Business Profile, Meta Ads e Google Ads. Nesta etapa a operação está em modo **Pré-Copiloto/Copiloto** — o objetivo é **somente leitura** (extração de métricas para diagnóstico e baseline). Nenhuma ação de campanha (pausar, mudar orçamento, criar anúncio) é executada aqui; isso só entra em fases posteriores, com aprovação humana explícita (ver `docs/03-roadmap-fases.md` e `docs/04-kpis-e-seguranca.md`).

> **Aviso importante:** telas, nomes de produto e fluxos de App Review/verificação de negócio da Meta e do Google mudam com frequência. Os nomes e a ordem dos passos abaixo refletem a documentação oficial no momento em que este guia foi escrito (agosto de 2026). Antes de executar cada etapa, confirme o passo exato na documentação oficial correspondente — não siga cegamente um nome de menu que pode ter sido renomeado. Os domínios oficiais a consultar são:
> - `developers.facebook.com` (Meta for Developers — apps, permissões, API)
> - `business.facebook.com` (Meta Business Suite / Business Manager)
> - `console.cloud.google.com` (Google Cloud Console — projeto, credenciais OAuth)
> - `ads.google.com` (Google Ads — Centro de API, developer token)

---

## Parte A — Meta (Instagram + Facebook + Meta Ads)

### A.0 Pré-requisitos

Antes de iniciar qualquer um dos dois caminhos abaixo, confirme que a Drone Experience tem:

1. Uma conta comercial (ou de criador) no Instagram, **vinculada** a uma Página do Facebook (a vinculação é feita nas configurações da Página ou do próprio app do Instagram).
2. Acesso de **administrador** ao Business Manager / Meta Business Suite (`business.facebook.com`) da empresa.
3. Acesso de administrador à **conta de anúncios** Meta Ads que será usada.

Sem esses três pontos, nenhum dos dois caminhos abaixo funciona — resolva-os primeiro com a Drone Experience.

Conforme já decidido no estudo de viabilidade (`docs/01-estudo-viabilidade.md`, seção 3), a recomendação é **começar pelo caminho MCP** (mais rápido, sem App Review próprio) e **migrar para app próprio** apenas se o volume de chamadas ou a criticidade da operação exigir controle total (ver Fase 7 do roadmap).

### A.1 Caminho rápido — MCP (recomendado para começar)

1. Verifique na documentação oficial da Meta (`developers.facebook.com`) se o conector/servidor MCP oficial de anúncios da Meta ("Ads AI Connectors") está disponível para a região e o tipo de conta da Drone Experience — esse recurso é relativamente novo e pode estar em beta ou com disponibilidade limitada.
2. Caso o conector oficial não esteja disponível ou não atenda à necessidade, avalie um provedor terceiro de MCP para Meta Ads (ex.: os citados no estudo de viabilidade) — nesse caso, verifique a política de dados e o plano de limite de chamadas do provedor antes de conectar.
3. Autentique via **OAuth**, usando o mesmo login do Business Manager da Drone Experience. O fluxo de OAuth é quem resolve o acesso às contas (Página, Instagram comercial, conta de anúncios) — você aprova, na própria tela de login da Meta, quais contas o conector pode acessar.
4. O que esse caminho **já resolve**: não é necessário criar um app próprio no Meta for Developers, não há processo de App Review a cumprir, e a autenticação/token fica sob responsabilidade do conector.
5. **Limitação a monitorar:** o volume de chamadas fica sujeito ao limite do plano do MCP (oficial ou terceiro) — planos de entrada tendem a ter cotas menores. Se o volume de extração diária da Fase 1/4 (Instagram + Facebook + Meta Ads, histórico + atualização diária) aproximar-se do limite do plano, é o sinal para avaliar a migração ao caminho de produção (Parte A.2).

### A.2 Caminho de produção — App próprio na Marketing API

Use este caminho quando o volume de chamadas justificar controle total (ver Fase 7 do roadmap), ou desde já, se a Drone Experience preferir não depender de um provedor de MCP.

1. **Criar o app.** Acesse `developers.facebook.com`, crie uma conta de desenvolvedor (se ainda não houver) e crie um novo app do tipo voltado a negócios/anúncios.
2. **Adicionar o produto Marketing API** ao app, na área de produtos do painel do app.
3. **Vincular o app ao Business Manager** da Drone Experience (isso é necessário para gerar tokens de System User mais adiante).
4. **Solicitar as permissões necessárias** para leitura de dados (escopo desta fase):
   - `ads_read` — leitura de dados de campanhas/insights da conta de anúncios.
   - `pages_read_engagement` — leitura de métricas de engajamento da Página do Facebook.
   - `instagram_basic` — leitura de dados básicos da conta comercial do Instagram.
   - `ads_management` só é necessária quando o projeto avançar para execução de ações (Fases 6–8); nesta fase de leitura, avalie se o app realmente precisa dela agora ou se pode ser solicitada mais adiante — pedir apenas o necessário acelera a revisão.
5. **Verificação de negócio (Business Verification).** É obrigatória para obter acesso avançado a permissões como `ads_management`/`ads_read` em produção. Envolve confirmar documentos legais da empresa dentro do Business Manager. Segundo a documentação oficial, esse processo costuma levar poucos dias úteis, mas pode se estender — inicie-o com antecedência.
6. **App Review.** Para usar as permissões em modo avançado (fora das contas onde você mesmo é admin), a Meta revisa o app: normalmente é preciso enviar uma gravação de tela (screencast) do fluxo de uso, uma política de privacidade e uma explicação de como os dados são usados. Prazo variável (de dias a poucas semanas) — confirme o prazo vigente na documentação oficial no momento da submissão.
7. **Gerar o token de acesso de longa duração via System User.** O caminho recomendado para produção é criar um **System User** dentro do Business Manager (não um token de usuário pessoal, que expira e depende de uma pessoa). Dentro do Business Manager: crie o System User, atribua a ele os ativos necessários (Página, conta de anúncios, conta do Instagram) e gere o token de acesso a partir desse System User, selecionando as permissões aprovadas no app. Tokens de System User em apps com acesso padrão tendem a não expirar por tempo (mas podem ser configurados como expirando em 60 dias, exigindo renovação periódica) — confirme o comportamento vigente na documentação oficial.

### A.3 Como obter os IDs necessários

- **ID da conta de anúncios** (formato `act_<ID>`): disponível no Gerenciador de Anúncios ou nas configurações da conta de anúncios dentro do Business Manager.
- **ID da Página do Facebook**: disponível nas configurações "Sobre"/"Informações da Página" ou via chamada à Graph API listando as Páginas do Business Manager.
- **ID da conta comercial do Instagram**: obtido consultando, via Graph API, a Página do Facebook vinculada (o Instagram comercial aparece como um campo relacionado da Página).

### A.4 Credenciais a guardar (Meta)

| Variável | O que é |
|---|---|
| `META_APP_ID` | ID do app criado no Meta for Developers |
| `META_APP_SECRET` | Chave secreta do app (nunca expor publicamente) |
| `META_ACCESS_TOKEN` | Token de acesso (System User, no caminho de produção) usado nas chamadas à API |
| `META_AD_ACCOUNT_ID` | ID da conta de anúncios, no formato `act_<ID>` |
| `META_PAGE_ID` | ID da Página do Facebook |
| `META_IG_BUSINESS_ID` | ID da conta comercial do Instagram |

---

## Parte B — Google (Google Ads + Google Business Profile)

### B.1 Google Ads API

1. **Criar (ou usar) um projeto no Google Cloud Console** (`console.cloud.google.com`).
2. **Ativar a Google Ads API** para esse projeto, na área de APIs e serviços do console.
3. **Criar credenciais OAuth 2.0** (tipo "ID do cliente OAuth") no mesmo console — isso gera o `client ID` e o `client secret` usados para autenticar chamadas à API em nome da conta de anúncios.
4. **Solicitar o developer token** no **Centro de API** dentro da interface do Google Ads (`ads.google.com`), a partir de uma conta gerente (MCC), se houver, ou da própria conta de anúncios. O token é emitido inicialmente com nível de acesso de **teste** (Test Account Access), que só funciona com contas de teste.
5. **Solicitar elevação de acesso** para nível **Basic** (produção) quando os dados reais precisarem ser lidos — isso exige preencher um formulário descrevendo o caso de uso e passa por revisão do Google. Segundo a documentação oficial, o Google introduziu um processo de verificação de marca que pode acelerar bastante essa aprovação quando o projeto do Google Cloud já está verificado — mas o prazo padrão ainda pode levar de horas a alguns dias; confirme o prazo vigente no momento da solicitação.
6. **Gerar o refresh token** por meio do fluxo OAuth 2.0 (usando o client ID/secret criados no passo 3), autenticando com uma conta Google que tenha acesso à conta de anúncios. O refresh token é o que permite à integração renovar o acesso sem exigir login manual repetido.
7. **Obter o Customer ID** da conta de anúncios (visível no canto superior da interface do Google Ads, no formato `XXX-XXX-XXXX`) e, se a conta operar sob uma conta gerente (MCC), o Customer ID do MCC também — ele é usado como `login-customer-id` nas chamadas feitas "através" do MCC.

### B.2 Google Business Profile API

1. O acesso à API do Google Business Profile **não é aberto por padrão** — é preciso enviar uma solicitação formal de acesso ao Google, demonstrando um caso de uso legítimo (gestão do próprio perfil de negócio ou de perfis de clientes).
2. Pré-requisitos típicos exigidos pelo Google: um projeto no Google Cloud, um perfil do Google Business Profile verificado e ativo, um site institucional válido e uma descrição clara do caso de uso.
3. **Ponto de atenção de prazo:** essa aprovação **não é automática nem imediata** — segundo a documentação oficial, o prazo de análise costuma levar de alguns dias a algumas semanas, e pedidos vagos ou incompletos são recusados com frequência. Isso significa que a integração via API do Google Business Profile **pode não estar pronta a tempo da Fase 1**.
4. **Alternativa temporária enquanto o acesso não é aprovado:** extrair manualmente os dados relevantes (visualizações, buscas, ligações, avaliações) diretamente do painel do Google Business Profile, ou usar a função de exportação/relatório do próprio painel, até que o acesso via API seja concedido. Isso não bloqueia o restante da Fase 1 — as demais fontes seguem seu fluxo normal.

### B.3 Credenciais a guardar (Google)

| Variável | O que é |
|---|---|
| `GOOGLE_ADS_DEVELOPER_TOKEN` | Token de desenvolvedor emitido no Centro de API do Google Ads |
| `GOOGLE_ADS_CLIENT_ID` | Client ID OAuth 2.0 criado no Google Cloud Console |
| `GOOGLE_ADS_CLIENT_SECRET` | Client secret OAuth 2.0 correspondente |
| `GOOGLE_ADS_REFRESH_TOKEN` | Refresh token gerado no fluxo OAuth, usado para renovar o acesso |
| `GOOGLE_ADS_CUSTOMER_ID` | Customer ID da conta de anúncios (sem hífens, formato exigido pela API) |
| `GOOGLE_ADS_LOGIN_CUSTOMER_ID` | Customer ID da conta gerente (MCC), quando aplicável |
| `GBP_ACCOUNT_ID` | ID da conta do Google Business Profile (quando o acesso via API for aprovado) |
| `GBP_LOCATION_ID` | ID do local/unidade dentro do Google Business Profile |

---

## Parte C — Segurança de credenciais

1. **Nunca commitar credenciais em texto puro** no repositório. Use um arquivo `.env` local, que **não** é versionado (ver `.gitignore` na raiz do projeto), baseado no template `config/.env.example` — copie o `.env.example` para `.env` e preencha os valores reais apenas localmente.
2. **Escopo mínimo de permissão.** Nesta fase Copiloto/leitura, gere tokens e permissões apenas com o alcance necessário para leitura (`ads_read`, `pages_read_engagement`, `instagram_basic` no lado Meta; escopos de leitura equivalentes no lado Google), quando a plataforma permitir esse nível de granularidade. Amplie o escopo somente quando o projeto avançar para fases com execução de ação.
3. **Registro de credenciais geradas.** Toda credencial criada (App ID, token, developer token etc.) deve ser registrada no log de contas do projeto, mantido em `templates/log-de-contas.md` (arquivo mantido por outro processo em paralelo — não é criado por este guia).
4. **Responsável por revogação/rotação.** Defina desde já, junto à Drone Experience, quem é o ponto de contato responsável por revogar ou rotacionar uma credencial em caso de suspeita de vazamento ou desligamento de alguém com acesso. Esse ponto de contato deve ser o mesmo (ou estar alinhado) com o "ponto de contato responsável por decisões acima dos limites definidos" já previsto no estudo de viabilidade (`docs/01-estudo-viabilidade.md`, seção 6).

---

## Parte D — Checklist rápido: "pronto para Fase 1"

- [ ] Conta comercial do Instagram confirmada e vinculada a uma Página do Facebook.
- [ ] Acesso de administrador ao Business Manager (Meta Business Suite) confirmado.
- [ ] Acesso de administrador à conta de anúncios Meta Ads confirmado.
- [ ] Caminho técnico Meta escolhido (MCP ou app próprio) e decisão registrada.
- [ ] Se MCP: conexão OAuth feita e contas (Página, Instagram, conta de anúncios) autorizadas.
- [ ] Se app próprio: app criado, produto Marketing API adicionado, permissões de leitura solicitadas, verificação de negócio iniciada/concluída, App Review submetido.
- [ ] Token de acesso Meta gerado (via System User, no caminho de produção) e validado com uma chamada de teste de leitura.
- [ ] IDs coletados: `META_AD_ACCOUNT_ID`, `META_PAGE_ID`, `META_IG_BUSINESS_ID`.
- [ ] Projeto criado no Google Cloud Console e Google Ads API ativada.
- [ ] Credenciais OAuth 2.0 do Google Ads criadas (`client ID`/`client secret`).
- [ ] Developer token do Google Ads solicitado (ao menos em nível de teste; solicitação de nível Basic enviada se dados de produção forem necessários já na Fase 1).
- [ ] Refresh token do Google Ads gerado e validado.
- [ ] `GOOGLE_ADS_CUSTOMER_ID` (e `GOOGLE_ADS_LOGIN_CUSTOMER_ID`, se houver MCC) coletados.
- [ ] Solicitação de acesso à API do Google Business Profile enviada (mesmo que a aprovação ainda esteja pendente).
- [ ] Plano de contingência definido para Google Business Profile enquanto o acesso via API não é aprovado (extração manual/exportação do painel).
- [ ] Arquivo `.env` local criado a partir de `config/.env.example`, preenchido e **não commitado** (checar `.gitignore`).
- [ ] Todas as credenciais geradas registradas em `templates/log-de-contas.md`.
- [ ] Responsável por revogação/rotação de credenciais definido e comunicado à equipe.
