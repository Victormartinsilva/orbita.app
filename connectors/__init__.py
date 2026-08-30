"""Conectores de leitura com plataformas externas (Fase 1 do roadmap).

Cada módulo aqui fala com UMA plataforma (Meta, Google Ads, Google Business Profile) e só
lê dados — nenhuma ação de campanha é criada/editada/pausada por este pacote. Por ser
somente leitura, nada aqui passa por `governance.avaliar_acao()` (essa porta é para ações,
não para consultas).

Sem credenciais configuradas (ver `config/.env.example` e
`docs/05-conexao-apis-passo-a-passo.md`), toda função retorna um dicionário
`{"disponivel": False, "motivo": "..."}` em vez de inventar número — regra 8 do projeto.
"""
