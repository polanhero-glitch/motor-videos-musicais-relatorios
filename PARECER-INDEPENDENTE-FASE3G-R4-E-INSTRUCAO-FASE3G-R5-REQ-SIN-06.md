# Parecer independente — Fase 3G-R4 e instrução da Fase 3G-R5 (REQ-SIN-06)

Data: 2026-12-15  
Commit avaliado: `71aa5dcddd2fa62ed70704ceb5efa2d13f6b5be1`

## Veredito

**Fase 3G-R4 aprovada documentalmente com uma ressalva técnica obrigatória R13.** A entrega fecha corretamente as ressalvas R10–R12 da revisão anterior:
- `right_censored` exige evidência atribuível cuja semântica de intervalo alcance a borda, sem aceitar mera proximidade;
- a exceção editorial `display_end < phonetic_end_lower_bound` foi proibida em pacote aprovável;
- os únicos estados normativos do preflight são `PREFLIGHT_PASS`, `PREFLIGHT_INCONCLUSIVE` e `PREFLIGHT_BLOCKED`, distintos de `SYNC_APPROVED`;
- matriz, fechamento e documentos de estado refletem a correção, sem alegar testes executados ou garantias implementadas.

A aprovação é documental. Não aprova algoritmo, arquitetura, REQ-SIN-06, G1, G2 ou G3.

## Pontos corretos

1. A separação entre `support_end`, timestamp representativo e suporte truncado está explícita.
2. A regra fail-closed classifica como `unknown` qualquer lacuna entre suporte positivo e borda, sem limiar de proximidade inventado.
3. A evidência agregada sem semântica válida no trecho final não basta.
4. A exceção editorial contraditória fica bloqueada para pacote aprovável e não pode ser contabilizada como acerto.
5. Os estados canônicos do preflight e a aprovação explícita de Angelo estão separados.
6. O status de contrato especificado, teste automatizado executado (nenhum) e garantia implementada (nenhuma) está honesto.

## R13 — Semântica operacional de `uncertainty_end` na derivação do limite inferior

A seção R10.4 usa:

```text
phonetic_end_lower_bound =
  min(terminal_boundary, last_positive_interval.support_end - uncertainty_end)
```

Mas o adendo não define `uncertainty_end` como campo obrigatório nem fixa sua semântica operacional. R10.2 exige `uncertainty` genérica; R10.4 usa `uncertainty_end` como escalar subtraível. Sem definição, implementações podem confundir desvio-padrão, erro médio, intervalo de confiança, resolução de quadro, latência, incerteza de timebase ou margem subjetiva — grandezas que não são intercambiáveis.

A Fase 3G-R5 deve especificar:
1. `uncertainty_end` é uma **margem temporal unilateral conservadora**, não desvio-padrão, erro médio ou tolerância arbitrária; valor não negativo, mesma unidade/timebase do `support_end`, com conversão rastreável.
2. A margem deve representar o máximo deslocamento plausível do limite final positivo para dentro do intervalo observado, segundo método e versão declarados. Registrar origem, cálculo, resolução, parâmetros e se o limite é determinístico ou probabilístico.
3. Se probabilístico, registrar cobertura/nível, método de calibração e população/condições a que se aplica. Sem calibração/evidência que sustente a cobertura, não tratar a margem como limite garantido.
4. A incerteza de timebase/conversão, janela/quadro e detecção/atribuição não pode ser somada ou omitida silenciosamente. Declarar componentes e regra de combinação conservadora, evitando dupla contagem quando já incluídos no suporte.
5. Se a margem não puder ser quantificada de forma defensável, não substituí-la por zero nem por valor padrão. O registro não sustenta limite numérico; classificar como `unknown` (ou definir explicitamente um tipo de censura sem limite numérico, mas isso exigiria revisão do contrato e da matriz, não inferência ad hoc).
6. Definir domínio e validação: valor finito, não negativo, unidade compatível; `support_end - uncertainty_end` deve permanecer dentro do intervalo em que a atividade positiva foi demonstrada. Se não, `unknown`.
7. Atualizar casos futuros para margem zero explicitamente justificada, margem positiva, margem ausente, unidade incompatível, valor negativo, valor não finito, incerteza probabilística não calibrada e dupla contagem.

A fórmula pode ser mantida se o adendo definir com precisão o que a margem representa. Não escolher números/tolerâncias sem evidência. O valor zero não pode ser default; só pode ser usado quando a fonte/método demonstrar que não há incerteza temporal residual relevante para aquele componente.

## Próxima atividade autorizada — Fase 3G-R5

Única atividade autorizada: correção **documental** de R13. Entregáveis:
1. novo adendo 3G-R5, prevalecendo apenas na definição/derivação de incerteza usada por R10.2/R10.4;
2. atualização da matriz normativa R12 e das linhas diretamente afetadas, inclusive R14 se necessário;
3. atualização do fechamento da Fase 3G, README, estado atual e Plano-mestre;
4. casos de teste futuros documentais, sem execução;
5. preservação de todo o histórico e distinção entre observação, contrato, teste executado e garantia implementada.

Depois da publicação, Muse deve parar para revisão independente.

## Limites

Não fazer arquitetura/framework, código, protótipo, execução, teste automatizado/acústico, abertura/escuta/cópia/hash/processamento de áudio, stem, música, prévia, vídeo, edit, download/instalação, corpus, anotadores, contratação ou gastos. Não modificar E4 humano REV2. Não aprovar REQ-SIN-06 nem G1/G2/G3. Não iniciar 3G-R6 automaticamente.

A regra permanente pré-edit permanece ativa: antes de cada edit, enviar a Angelo o teste com áudio da música/gravação/trecho exatos; somente aprovação explícita vinculada ao manifesto exato libera aquela edit. Silêncio não aprova.

**Estado:** 3G-R4 aprovada documentalmente; R13 pendente; próxima fase autorizada somente no escopo documental descrito.
