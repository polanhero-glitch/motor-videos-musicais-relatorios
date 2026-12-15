# Parecer independente — revisão da Fase 3G-R6 e correções obrigatórias

Data: 15/12/2026. Revisão do commit `d5e9797af6d95707463c07de50fe8122a6a015e2`.

## Veredito

**A Fase 3G-R6 está aprovada quanto à direção, cobertura temática e honestidade de escopo, mas não está fechada documentalmente.** Os 72 cenários sintéticos e os oráculos são uma base sólida. A matriz separa corretamente exemplos, oráculos, testes executados e garantias implementadas; não há alegação indevida de execução, precisão independente, trava implementada ou aprovação de REQ-SIN-06/G1/G2/G3.

Antes do fechamento, são obrigatórias as três correções abaixo. Trata-se de uma rodada corretiva ainda dentro do escopo documental da R6, não de autorização para 3G-R7.

## Achados obrigatórios

### R6-C1 — Campos e imutabilidade do evento A incompletamente cobertos

A 3G-R1 define que o evento externo e append-only `A` contém: decisão/feedback literal de Angelo, autor, instante, escopo aprovado e `manifest_hash = hash(M)`. O cenário SCN-A01 verifica apenas hash e escopo. Os oráculos I1/I2 também não enumeram os campos obrigatórios nem um teste explícito de imutabilidade do próprio evento A.

**Correção exigida:**
- Explicitar o esquema mínimo de A com decisão/feedback literal, autor, instante inequívoco (com fuso/timezone), escopo e `manifest_hash`; registrar também o tipo/propósito da decisão para distinguir aprovação de sincronia de decisão editorial/aceite de apresentação.
- Exigir que A seja externo a M, append-only e não editável/excluível. Correção ou revogação posterior, se aplicável, deve ser novo evento referenciado, nunca mutação retroativa.
- Acrescentar cenários negativos para campo obrigatório ausente, tentativa de editar/apagar A e tentativa de reutilizar A para outro manifesto.
- Atualizar os critérios objetivos e a rastreabilidade.

### R6-C2 — Fronteira da última ocorrência precisa aplicar R3 da 3G-R1

A invariante `display_end <= next_start` não fornece um `next_start` para a última ocorrência. A 3G-R1 já definiu `terminal_boundary` e suas três condições: guarda válida; fim do recorte quando não há canto posterior, com censura honesta; ou bloqueio/inconclusão quando há canto posterior sem guarda ou não há limite defensável.

A R6 menciona `terminal_boundary` em outras regras, mas não fecha explicitamente o operador da última ocorrência na invariante de não sobreposição. A frase “inclusive a última exibida” não define o valor substituto de `next_start`.

**Correção exigida:**
- Definir: para ocorrência com sucessora, limite = `next_start`; para a última ocorrência, limite = `terminal_boundary` válido, derivado conforme 3G-R1 R3.
- Não transformar `terminal_boundary` em `phonetic_end` nem copiar automaticamente o teto para `display_end`.
- Repetir os três casos de R3 em cenários explícitos, incluindo última ocorrência sem sucessora, canto posterior sem guarda e ocorrência com guarda.
- Violação ou ausência de limite defensável deve bloquear ou permanecer inconclusiva conforme o contrato aplicável; nunca criar limite implícito.

### R6-C3 — Decisão editorial/aceite de apresentação não pode se confundir com SYNC_APPROVED

SCN-C06 e SCN-F04 reconhecem que Angelo pode aprovar uma apresentação inconclusiva ou uma exceção editorial, sem convertê-la em prova fonética. Porém, a modelagem do evento A não separa explicitamente o tipo de decisão e a transição do gate. Isso deixa margem para um consumidor futuro registrar um A válido e promover indevidamente o gate a `SYNC_APPROVED`.

**Correção exigida:**
- Diferenciar, no evento A, pelo menos o propósito da decisão: aprovação de sincronismo para manifesto com `PREFLIGHT_PASS`, aceite de apresentação diagnóstica/inconclusiva e decisão editorial.
- Somente a aprovação explícita de sincronismo, sobre hash exato e pacote elegível segundo os oráculos, pode produzir `SYNC_APPROVED`.
- Aceite de apresentação/editorial permanece registrado e escopado ao manifesto, mas não altera o preflight, não prova sincronismo, não produz `SYNC_APPROVED` e não libera `FINAL_EDIT_RENDER`.
- Acrescentar cenário que tente promover cada um desses dois últimos tipos de decisão a `SYNC_APPROVED` e exija rejeição.

## Pontos aprovados que devem ser preservados

- Os 72 cenários são sintéticos; não reutilizam áudio, letras ou timestamps reais.
- A separação entre `PREFLIGHT_PASS`, `PREFLIGHT_INCONCLUSIVE`, `PREFLIGHT_BLOCKED` e o gate de Angelo está bem encaminhada.
- A censura à direita, a margem unilateral residual e a falha segura não recebem tolerância/margem inventada.
- A exceção editorial não é acerto nem liberação final.
- `DIAGNOSTIC_PREVIEW` e `FINAL_EDIT_RENDER` permanecem operações distintas.
- A R6 não executou testes automatizados, não implementou trava, não escolheu arquitetura e não valida precisão.
- O fechamento não altera E4 humano REV2 nem aprova REQ-SIN-06/G1/G2/G3.

## Próxima atividade autorizável

A única atividade indicada é a correção documental **3G-R6-R1**, conforme a instrução vinculada. Atualizar matriz, oráculos e fechamento; reconciliar README, estado atual e Plano-mestre; preservar os documentos e commits históricos; depois parar para nova revisão independente.

Não iniciar R7, arquitetura, implementação, código, execução de testes, áudio, vídeo, edit, nova medição, contratação, contato, compartilhamento ou gasto. A regra permanente pré-edit continua ativa: teste de sincronia do material exato e aprovação explícita de Angelo para aquele manifesto antes de qualquer edit.
