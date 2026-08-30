---
tema: expansao-multicliente
fonte-completa: ../../docs/08-expansao-multicliente.md
---

# Expansão multicliente

## A tese

A Drone Experience é o **cliente-piloto**, não o produto final. Para atender um segundo, décimo ou quinquagésimo cliente sem reescrever os 6 agentes, o conhecimento específico de cada cliente precisa sair de dentro dos prompts e virar dado — arquitetura **Kernel + Client Pack**:

- **Kernel** (igual para todos, versionado): as 10 regras do sistema, prioridade de KPI, 3 níveis de aprovação, fases de autonomia, formato de decisão padrão, os 6 agentes com prompt parametrizado, design system Órbita.
- **Client Pack** (um por cliente): `cliente.yaml` (nicho, praça, ICP), `metas.yaml` (tetos, CPL alvo), `ofertas.yaml`, acervo de criativos, pesos do VIDEO SCORE do vertical.

**Regra de ouro:** nunca existe fork de prompt por cliente — o que é melhoria geral entra no Kernel; o que é específico entra no Client Pack.

## Isto já tem uma primeira prova real

`governance/config.py` já lê os tetos de gasto de `client_packs/drone-experience/metas.yaml` em vez de tê-los fixos no código — é a arquitetura Kernel/Client Pack funcionando de verdade pela primeira vez, não só desenhada. `cliente.yaml` também existe. O resto (agentes com prompt totalmente parametrizado, `pesos-video.yaml`, `marca.css` por cliente) segue como visão, ainda não implementado. Ver [06-codigo-e-testes.md](06-codigo-e-testes.md).

## O que muda de verdade por vertical (quando houver 2º cliente)

Só três coisas: pesos do VIDEO SCORE, balanço de canal (criar demanda × capturar demanda), e a definição de conversão (orçamento fechado, lead, mensagem no WhatsApp, agendamento).

## Decisões ainda pendentes (não confundir com decisão tomada)

1. Formato de venda para os clientes 2–5 (serviço assistido ou já white-label).
2. Vertical do segundo cliente (repetir o mesmo modelo — outra agência de marketing/produção audiovisual — ou testar vertical distante).
3. Nome/marca definitiva da plataforma — "Órbita" é proposta, não decisão.
4. Quem opera a fila de aprovações no modelo white-label.

## Relacionados

- [06-codigo-e-testes.md](06-codigo-e-testes.md) — a implementação real do Client Pack
- [07-design-e-produto-orbita.md](07-design-e-produto-orbita.md) — a interface que torna isso vendável
