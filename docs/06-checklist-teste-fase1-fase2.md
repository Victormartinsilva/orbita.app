# Checklist de Teste — Validação da Fase 1 e Fase 2

Checklist prático e sequencial para a Drone Experience (e quem estiver operando o projeto) executar nesta semana e confirmar que a Fase 1 e a Fase 2 do roadmap (`docs/03-roadmap-fases.md`) estão funcionando de verdade, não apenas configuradas no papel. Cada item deve poder ser marcado como feito ou não feito — nada aqui é reflexão abstrata.

Lembrete de contexto: nesta etapa a operação está em modo **Pré-Copiloto** — só leitura e diagnóstico, nenhuma ação de campanha é executada automaticamente.

---

## Bloco 1 — Validar Fase 1 (conexão e dados)

- [ ] Acesso administrativo ao Business Manager confirmado.
- [ ] Acesso administrativo à conta de anúncios Meta (Meta Ads) confirmado.
- [ ] Acesso administrativo à conta Google Ads confirmado.
- [ ] Acesso administrativo ao Google Business Profile confirmado.
- [ ] Credenciais geradas conforme `docs/05-conexao-apis-passo-a-passo.md` (`META_APP_ID`, `META_ACCESS_TOKEN`, `META_AD_ACCOUNT_ID`, `META_PAGE_ID`, `META_IG_BUSINESS_ID`, `GOOGLE_ADS_DEVELOPER_TOKEN`, `GOOGLE_ADS_CLIENT_ID`, `GOOGLE_ADS_REFRESH_TOKEN`, `GOOGLE_ADS_CUSTOMER_ID`, `GBP_ACCOUNT_ID`, `GBP_LOCATION_ID`).
- [ ] Cada credencial gerada registrada como uma linha em `templates/log-de-contas.md` (sem valor de token/senha na tabela — só o registro de que existe e seu status).
- [ ] Arquivo `.env` criado localmente a partir de `config/.env.example`, preenchido com os valores reais.
- [ ] Confirmado que `.env` está no `.gitignore` e não foi commitado em nenhum momento.
- [ ] Primeira extração manual de teste: últimos 30 dias de métricas de Instagram/Facebook puxados com sucesso.
- [ ] Primeira extração manual de teste: últimos 30 dias de métricas de Meta Ads puxados com sucesso.
- [ ] Primeira extração manual de teste: últimos 30 dias de métricas de Google Ads puxados com sucesso.
- [ ] Primeira extração manual de teste: dados básicos do Google Business Profile (avaliações, visualizações, ações no perfil) puxados com sucesso.
- [ ] Checagem manual de sanidade: números extraídos de cada fonte batem com o que aparece nos painéis oficiais das respectivas plataformas (comparação direta, não estimativa).
- [ ] Agente `analista-marketing` invocado pedindo um diagnóstico inicial a partir dos dados extraídos.
- [ ] Relatório gerado pelo `analista-marketing` revisado: os achados fazem sentido e são plausíveis frente ao que se conhece do negócio (nenhum número absurdo ou contraditório sem explicação).
- [ ] `templates/dashboard-executivo.md` preenchido com os números reais coletados (não com placeholders).
- [ ] **Critério de sucesso da Fase 1:** ambiente conectado (todas as fontes acima) + primeiro relatório de baseline revisado e aprovado por um humano da Drone Experience.

## Bloco 2 — Validar Fase 2 (padrão de vídeo e relatórios)

- [ ] 2 a 3 vídeos reais já publicados pela Drone Experience selecionados como casos de teste.
- [ ] Entre os vídeos selecionados, há pelo menos um com desempenho conhecido bom e um com desempenho conhecido ruim (para servir de contraste).
- [ ] Agente `video-analyzer` executado no primeiro vídeo, preenchendo `templates/video-score.md` (nota técnica, nota de marketing, nota final e diagnóstico).
- [ ] Agente `video-analyzer` executado no segundo vídeo, preenchendo `templates/video-score.md` completo.
- [ ] Agente `video-analyzer` executado no terceiro vídeo (se selecionado), preenchendo `templates/video-score.md` completo.
- [ ] Nota/diagnóstico de cada vídeo comparado com o desempenho real conhecido daquele vídeo.
- [ ] Caso o vídeo que performou mal na prática tenha recebido nota alta (ou vice-versa): critérios/pesos do `video-score.md` revisados e ajustados antes de confiar no VIDEO SCORE em produção.
- [ ] Periodicidade dos relatórios definida junto com a Drone Experience (ex.: relatório do Analista semanal, dashboard do Diretor quinzenal) e registrada por escrito.
- [ ] Formato de relatório padronizado (`templates/dashboard-executivo.md` e/ou `templates/video-score.md`) apresentado e aprovado pela Drone Experience.
- [ ] **Critério de sucesso da Fase 2:** pelo menos 2 vídeos avaliados com nota e diagnóstico que fazem sentido frente ao desempenho real, e um template de relatório aprovado pela Drone Experience.

## Bloco 3 — Sinal de prontidão para a Fase 5 (modo Copiloto pleno)

- [ ] Critério de sucesso da Fase 1 atingido (marcado acima).
- [ ] Critério de sucesso da Fase 2 atingido (marcado acima).
- [ ] Teto de gasto diário definido e registrado (mesmo que a execução ainda seja manual nesta fase).
- [ ] Teto de gasto mensal definido e registrado.
- [ ] Meta de performance mínima definida (ex.: CPL máximo aceitável) e registrada.
- [ ] Ponto de contato responsável pela Drone Experience definido para revisar e aprovar as sugestões diárias/periódicas do Copiloto.
- [ ] Ponto de contato tem disponibilidade confirmada (ex.: revisão diária ou em janela de tempo definida) para não travar o fluxo de aprovação.

---

*Este checklist deve ser reexecutado (ou revisado) sempre que uma nova conta/ativo for conectado, ou sempre que os critérios de avaliação de vídeo forem alterados — não é um exercício único.*
