---
tema: design-e-produto
fonte-completa: ../../docs/07-design-system.md
---

# Design e produto — "Órbita"

## O que é

"Órbita" é o nome de produto proposto (ainda não decidido formalmente — ver [08-expansao-multicliente.md](08-expansao-multicliente.md), seção de decisões pendentes) para a interface humana do motor de agentes: onde um operador leria o diagnóstico, aprovaria/recusaria ações e auditaria o que foi feito. É a materialização visual do sistema de 3 níveis de aprovação e da trilha de auditoria.

- Tokens de design: `design/tokens.css` (cor, tipografia, espaçamento — dark-first, com tema claro para relatório/impressão).
- Protótipo navegável: `design/prototipo-orbita.html` (arquivo único, já revisado e corrigido: acessibilidade, contraste, responsividade, uso correto dos tokens).
- Especificação completa: `docs/07-design-system.md`.

## Regras de design que carregam a governança do projeto

- As 3 cores semânticas de nível de aprovação (`--ob-advisory` verde / `--ob-caution` âmbar / `--ob-warning` vermelho) são **travadas** — nenhum cliente white-label pode sobrescrevê-las pela cor de marca.
- KPIs de vaidade (alcance/engajamento/visualizações) são visualmente subordinados aos KPIs de conversão — nunca do mesmo tamanho ou mais destacados.
- O componente VIDEO SCORE tem um estado explícito de "material insuficiente" — nunca fabrica nota quando não há vídeo de verdade.

## Chat do Conselho no protótipo

Desde 2026-08-30, o protótipo tem um 8º componente: um painel de chat global (botão flutuante +
drawer) acessível em cima de qualquer uma das 5 telas — não é uma 6ª tela nem substitui nenhuma
das existentes. Renderiza o formato real do Conselho (ver `conselho/`), mas com conteúdo de
exemplo fixo — é mock, não está de fato chamando os agentes `conselho-*`.

## Status

Protótipo estático (mock), sem dado real, sem backend. Não está conectado a `governance/` nem a nenhuma API. É trabalho de visão de produto, explicitamente secundário à validação da Drone Experience como cliente-piloto (ver [04-roadmap-e-status-atual.md](04-roadmap-e-status-atual.md)).

## Relacionados

- [08-expansao-multicliente.md](08-expansao-multicliente.md) — por que existe um produto além do cliente único
- [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md) — as regras que a interface materializa
