# Log de Contas e Credenciais

Registro de toda conta, ativo digital ou credencial conectada ao sistema de marketing assistido por IA da Drone Experience. Toda vez que uma nova fonte de dados ou canal for conectado (Instagram, Facebook, Google Business Profile, Meta Ads, Google Ads, ou qualquer outro que venha a ser adicionado), uma linha deve ser criada aqui.

O passo a passo de como cada credencial abaixo é gerada (App ID, Access Token, Developer Token, Refresh Token, IDs de conta) está em `docs/05-conexao-apis-passo-a-passo.md`. Este log não substitui aquele guia — ele apenas rastreia o resultado: o que foi conectado, por quem, com que nível de acesso e com que status.

## Tabela de contas

| Ativo/Conta | Plataforma | ID da conta/ativo | Nível de acesso | Método de conexão | Data de conexão | Responsável | Status | Observações |
|---|---|---|---|---|---|---|---|---|
| @droneexperience | Instagram Business | `IG_BUSINESS_ID: [...]` | Leitura | MCP | 2026-08-29 | Victor | Ativo | Conta de exemplo (fictícia) para ilustrar o preenchimento — conectada só para extração de métricas, sem permissão de publicação. |
| [...] | [Instagram / Facebook / GBP / Meta Ads / Google Ads] | [...] | [Leitura / Leitura+Escrita / Admin] | [MCP / App próprio / Manual] | [AAAA-MM-DD] | [...] | [Ativo / Pendente / Revogado] | [...] |

*Adicionar uma linha por ativo/conta conectado. Não deixar linhas de exemplo genéricas — apagar ou marcar claramente como "exemplo" quando o log for preenchido para valer.*

## Boas práticas

- **Revisar este log mensalmente**: conferir se todas as contas listadas como "Ativo" ainda devem estar ativas, e se o nível de acesso de cada uma continua sendo o mínimo necessário para a função.
- **Revogar imediatamente** o acesso de qualquer pessoa que deixe de trabalhar no projeto — atualizar o status da linha correspondente para "Revogado" e registrar a data nas observações.
- **Nunca registrar o valor de um token, senha ou segredo diretamente nesta tabela.** Este log documenta *que* uma credencial existe e qual o seu status (ativa, pendente, revogada) — não o valor secreto em si. O valor real (`META_ACCESS_TOKEN`, `GOOGLE_ADS_REFRESH_TOKEN`, etc.) fica somente no arquivo `.env` local, fora de controle de versão, conforme `config/.env.example` e o guia `docs/05-conexao-apis-passo-a-passo.md`.
- Ao criar uma credencial nova, gerar com o escopo mínimo necessário (ex.: `ads_read` em vez de `ads_management` quando só leitura for necessária nesta fase do projeto).
- Se uma credencial for suspeita de vazamento ou uso indevido, revogar na plataforma de origem primeiro, e só depois atualizar este log.
