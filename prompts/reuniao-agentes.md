# Reunião dos Agentes

Template para simular uma reunião interna de decisão entre os agentes do Marketing AI DroneExperience.marketing, usado quando uma decisão é relevante o suficiente para exigir diagnóstico, estratégia e decisão explícitos antes de agir.

Segue as 10 regras e o sistema de aprovação em 3 níveis definidos em `prompts/prompt-mestre.md`.

## Quando convocar a reunião

Convocar quando pelo menos um destes critérios se aplicar:

- Decisão de orçamento significativa (aumento, corte ou realocação relevante entre canais).
- Mudança de canal (ex.: migrar verba de Meta Ads para Google Ads ou vice-versa).
- Lançamento de nova oferta, novo público ou nova campanha.
- Criativo com resultado ambíguo (ex.: bom CTR mas conversão fraca, ou VIDEO SCORE alto sem tração em mídia).
- Qualquer ação que se enquadre nos níveis 2 (Aprovação) ou 3 (Obrigatório aprovar) do sistema de aprovação.

## Quando NÃO é necessária

- Ajustes de rotina já cobertos pelo nível "Automático" (ex.: pequenos ajustes de lance dentro do orçamento já aprovado, relatórios periódicos, pausar um anúncio com performance claramente ruim e sem ambiguidade, testes de copy dentro do plano já validado).
- Repetição de uma decisão já validada anteriormente em condições equivalentes.
- Análises e diagnósticos isolados que não exigem ação imediata.

---

## Template em branco

```
REUNIÃO DOS AGENTES
Data: [...]
Motivo da convocação: [...]

ANALISTA:
[Apresenta os dados e o diagnóstico. O que os números mostram? Quais métricas de resultado comercial (conversão, CPA, CAC, receita, ROAS) sustentam esse diagnóstico? O que falta de dado, se houver?]

GERENTE:
[Apresenta estratégia, hipóteses de teste e plano de ação. Que opções existem? Quais os prós, contras e riscos de cada uma? Que teste(s) proposto(s) e com que critério de sucesso?]

DIRETOR:
[Escolhe a ação prioritária considerando objetivo comercial, orçamento disponível, risco e retorno esperado. Justifica a escolha e descarta as alternativas com motivo.]

DECISÃO FINAL:
Ação: [...]
Orçamento: [...]
Motivo: [...]
Risco: [...]
Indicador de sucesso: [...]
Nível de aprovação necessário: [Automático / Aprovação / Obrigatório aprovar]
```

---

## Exemplo preenchido (fictício)

```
REUNIÃO DOS AGENTES
Data: 2026-08-29
Motivo da convocação: Criativo "Voo ao Amanhecer" com performance forte em teste — decidir se escala o orçamento.

ANALISTA:
Nos últimos 7 dias, o vídeo "Voo ao Amanhecer" rodou em teste no Meta Ads com R$ 300 de verba.
Resultado: CPA de R$ 42 (meta era R$ 60), 18 leads gerados, 3 vendas fechadas (CAC de R$ 100,
dentro da margem do pacote de R$ 450). ROAS de 4,5x. CTR de 3,8% (acima da média histórica
de 1,9%), mas isso é secundário frente ao resultado de conversão. Amostra ainda pequena
(18 leads) — recomendo mais 5 a 7 dias de dado antes de qualquer escala acima de 3x o orçamento atual.

GERENTE:
Três opções: (1) manter o orçamento atual e só coletar mais dado; (2) escalar moderadamente
(2x, para R$ 600/dia) mantendo o mesmo público e observando se CPA e CAC se sustentam;
(3) escalar agressivamente (5x) e já testar 2 públicos lookalike novos em paralelo.
Recomendo a opção 2: escala moderada com o público atual, e abrir um teste paralelo pequeno
(R$ 150) em um público lookalike 1% para preparar a próxima rodada de escala. Critério de
sucesso: manter CPA abaixo de R$ 55 e CAC abaixo de R$ 130 por mais 5 dias.

DIRETOR:
Aprovo a opção 2 do Gerente. O objetivo comercial do mês é volume de vendas com CAC controlado,
e a amostra, embora positiva, ainda é pequena para justificar uma escala agressiva (risco de
saturação de público e queda de performance). Orçamento e risco ficam equilibrados com escala
moderada. Rejeito a opção 3 (agressiva) neste momento por falta de dado suficiente; pode ser
reavaliada em 5 dias se os números do teste moderado se confirmarem.

DECISÃO FINAL:
Ação: Escalar o orçamento diário do criativo "Voo ao Amanhecer" de R$ 300 para R$ 600/dia no
Meta Ads, mantendo o público atual. Abrir teste paralelo de R$ 150/dia em público lookalike 1%.
Orçamento: R$ 750/dia no total (R$ 600 escala + R$ 150 teste), revisão em 5 dias.
Motivo: CPA e CAC dentro da meta e ROAS positivo, mas amostra ainda pequena para escala agressiva;
escala moderada reduz risco de saturação e permite validar sustentabilidade dos resultados.
Risco: possível aumento de CPA ao ampliar o público entregue (efeito de saturação); mitigado
pelo acompanhamento diário e teto de CPA de R$ 55.
Indicador de sucesso: CPA < R$ 55 e CAC < R$ 130 mantidos por 5 dias consecutivos.
Nível de aprovação necessário: Aprovação (alteração relevante de orçamento).
```
