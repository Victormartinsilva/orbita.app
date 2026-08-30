---
tema: perguntas-frequentes
documento-vivo: true
---

# Perguntas frequentes já respondidas pelo Conselho

**Documento vivo.** Quando o Conselho (ou qualquer conselheiro isolado) responder uma pergunta que provavelmente vai se repetir, adicione um resumo aqui — pergunta + resposta curta + link para a fonte/decisão completa. Objetivo: não reabrir o mesmo debate do zero toda vez.

## O sistema já está seguro para automatizar de verdade?

Não ainda. A governança já existe em código e testada (`governance/`), mas os tetos de gasto usados por ela (`client_packs/drone-experience/metas.yaml`) ainda são valores ilustrativos, não os números reais do cliente. E nenhuma credencial de API está conectada — não há nada para "automatizar" de fato hoje. Ver [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md) e [05-conexao-de-apis-e-credenciais.md](05-conexao-de-apis-e-credenciais.md).

## Por que não seguimos direto para múltiplos clientes / o produto "Órbita"?

Porque nada disso foi validado com um cliente real ainda — nem o cliente-piloto. O Conselho (Contrário e Outsider) sinalizou isso como risco de escopo prematuro. A decisão registrada foi: trabalho de produto pode continuar em paralelo, mas não substitui nem bloqueia a validação da Fase 1/2 com a Drone Experience. Ver [09-decisoes-e-historico.md](09-decisoes-e-historico.md).

## Por que não tem git nessa pasta?

Decisão explícita do usuário, ainda vigente. É um risco em aberto e conhecido (ver seção "Riscos em aberto" em [09-decisoes-e-historico.md](09-decisoes-e-historico.md)), não um esquecimento.
