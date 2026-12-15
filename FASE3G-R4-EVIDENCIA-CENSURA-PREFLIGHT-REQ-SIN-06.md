# Fase 3G-R4 — Evidência de censura à direita, exceção editorial e estados canônicos do preflight (REQ-SIN-06)

Data: 2026-12-15. Escopo exclusivamente documental, conforme parecer independente da Fase 3G-R3 (`b35302f`, ressalvas R10–R12) e instrução da Fase 3G-R4 (`e7db881`). Nenhum código foi escrito, alterado ou executado; nenhum áudio foi aberto, ouvido, copiado, hasheado ou processado; nenhum teste, prévia, vídeo ou edit foi gerado; nada foi baixado, instalado ou gasto. Nenhuma arquitetura ou framework é escolhido aqui.

Este adendo fecha documentalmente R10–R12 e prevalece sobre a [Fase 3G](FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md) e os adendos [3G-R1](FASE3G-R1-CORRECOES-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), [3G-R2](FASE3G-R2-FRONTEIRA-TERMINAL-SINCRONISMO-REQ-SIN-06.md) e [3G-R3](FASE3G-R3-CENSURA-DIREITA-SINCRONISMO-REQ-SIN-06.md) somente nos pontos explicitamente corrigidos abaixo. Os documentos anteriores são preservados integralmente como histórico, sem reescrita. A [matriz de rastreabilidade](FASE3G-MATRIZ-RASTREABILIDADE-SINCRONISMO-REQ-SIN-06.md) (linha normativa R12 e linhas diretamente afetadas), o [fechamento da Fase 3G](FECHAMENTO-FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), o README, o estado atual e o Plano-mestre foram atualizados na mesma entrega, sobre as versões remotas mais recentes.

Regra permanente ativa e inalterada: antes de toda edit, teste de sincronia com áudio da música/gravação/trecho exatos enviado a Angelo; edit só após aprovação explícita dele, vinculada ao manifesto exato. Silêncio não aprova. Nada aqui reinterpreta aprovações anteriores nem muda o escopo.

## R10 — Evidência reproduzível para `right_censored` versus `unknown`

### R10.1 — O que precisa ser provado

`right_censored` afirma uma coisa só: **a atividade vocal daquela ocorrência foi observada alcançando a borda do recorte** (`terminal_boundary` quando o teto é o fim do recorte), sem que o fim exato tenha sido observado. Não afirma quando a voz terminou, nem duração total, nem que qualquer duração visual esteja correta.

Atividade "perto" da borda não basta. Sem evidência cujo suporte temporal alcance defensavelmente a borda, o estado é `unknown`, com `phonetic_end` e `phonetic_end_lower_bound` nulos e motivo registrado. Nenhuma tolerância temporal é inventada por este adendo: não existe distância máxima aceitável entre a última evidência e a borda que, por si só, autorize `right_censored`.

### R10.2 — Registro de evidência obrigatório

Toda classificação `right_censored` exige um registro de evidência reproduzível no manifesto, contendo no mínimo:

| Campo | Conteúdo |
|---|---|
| `occurrence_id` | A ocorrência à qual a atividade é atribuída (repetições são ocorrências distintas) |
| `method` | Método e versão: descritor acústico nomeado, sequência de quadros/subjanelas, escuta/curadoria humana ou adjudicação, com parâmetros que afetam a decisão |
| `source` | Fonte observada (mixagem, stem ou outra), com proveniência do 3G-R1 R4 |
| `timebase` / `unit` | Timebase e unidade de todos os instantes do registro, com conversões rastreáveis |
| `support_start` / `support_end` | Suporte temporal efetivo da observação/janela que sustenta a decisão, antes de qualquer corte pela borda; se o suporte for truncado pelo recorte, registrar também o suporte truncado |
| `representative_timestamp` | Instante representativo da janela (centro, início, fim ou outro), com a convenção declarada; nunca substitui o suporte |
| `last_positive_interval` | Último intervalo com evidência positiva de atividade da ocorrência: início, fim do suporte e resultado |
| `negative_evidence_after` | Existência ou ausência de intervalo negativo/inativo observado entre o último positivo e a borda |
| `uncertainty` | Incerteza de fronteira do método, com origem; ausência de incerteza declarada é registrada como tal, não como zero |
| `attribution` | Por que a atividade pertence a esta ocorrência e não a outra voz, backing, instrumento, cauda ou reverberação |
| `phonetic_end_lower_bound` | Valor derivado pela regra R10.4, com a derivação registrada |

Legenda, duração visual, *hold*, curadoria de apresentação, `display_end` e `terminal_boundary` **nunca** são evidência de atividade vocal e nunca entram neste registro como prova. A seta continua única: evidência acústica/humana → estado do fim fonético → decisão de apresentação.

### R10.3 — Critério de cobertura da borda (fail-closed)

A classificação é `right_censored` **se e somente se** todas as condições abaixo forem satisfeitas a partir do registro:

1. **Suporte alcança a borda.** O fim do suporte do último intervalo positivo é maior ou igual à borda do recorte: `last_positive_interval.support_end >= terminal_boundary`, na mesma timebase. Se `support_end < terminal_boundary`, há uma lacuna não observada entre a última evidência e a borda e o estado é `unknown`, qualquer que seja o tamanho da lacuna. Não há margem de proximidade que converta lacuna em cobertura.
2. **Semântica de intervalo válida.** O resultado positivo precisa valer para o trecho final do suporte, não apenas para a janela agregada. Um descritor que só afirma "houve energia/atividade em algum ponto da janela" não prova atividade na borda, mesmo que o suporte da janela cruze a borda: nesse caso, sem subjanela/quadro final positivo ou declaração equivalente do método, o estado é `unknown`.
3. **Sem evidência negativa posterior.** Nenhum intervalo observado de inatividade, silêncio vocal ou fim da ocorrência pode existir entre o início do último intervalo positivo e a borda. Se o fim foi observado, o estado é `observed`; se a evidência é conflitante e não resolvida, é `unknown`.
4. **Atribuição defensável.** A atividade na borda é atribuível à ocorrência com o método declarado. Ambiguidade não resolvida com outra voz, backing, instrumento ou cauda/reverberação torna o caso `unknown`.
5. **Incerteza não destrói a prova.** A incerteza registrada não pode tornar indistinguível se o suporte alcança a borda nem a qual ocorrência a atividade pertence. Se, descontada a incerteza pela regra R10.4, não restar instante defensavelmente provado dentro do último intervalo positivo, o estado é `unknown`.

Timestamp representativo anterior à borda é compatível com `right_censored` somente quando o **suporte** alcança a borda e as condições 2–5 valem: por exemplo, uma janela cujo centro fica antes da borda, mas cujo suporte truncado termina na borda e cuja subjanela final é positiva. O que sustenta a classificação é o suporte com semântica de intervalo, nunca o timestamp representativo isolado.

Escuta humana segue a mesma regra: o registro declara que a voz da ocorrência foi ouvida ativa até o corte, com intervalo de escuta terminando na borda, autoria, incerteza e atribuição. "Parecia continuar" sem esse registro é `unknown`.

### R10.4 — Derivação do limite inferior

`phonetic_end_lower_bound` é o último instante defensavelmente provado de atividade, derivado e registrado assim:

```text
phonetic_end_lower_bound =
  min(terminal_boundary, last_positive_interval.support_end - uncertainty_end)
```

com três guardas:

- se o resultado for anterior ao início do último intervalo positivo, a evidência não sustenta a classificação: estado `unknown`, limite inferior nulo;
- o limite nunca é posterior à borda e nunca é preenchido com `terminal_boundary` por conveniência: igualdade com a borda só quando a derivação acima realmente a produz;
- o limite pode ficar anterior à borda (incerteza de fronteira, última subjanela analisável) sem invalidar `right_censored`, desde que o critério R10.3 esteja satisfeito. Ele prova atividade até o limite, e nada além dele.

### R10.5 — Casos que obrigam `unknown`

Sem prejuízo de outros: suporte do último positivo termina antes da borda; janela agregada sem semântica de intervalo no trecho final; evidência negativa ou conflitante não resolvida após o último positivo; atribuição ambígua; incerteza que apaga o instante provado; registro incompleto (sem método, suporte, timebase ou proveniência); evidência derivada de legenda/`display_end`/`terminal_boundary`. Em todos, `phonetic_end` e `phonetic_end_lower_bound` são nulos, o motivo é registrado e nenhuma duração visual ganha base fonética.

Transições continuam exigindo evidência nova e novo manifesto, preservando o anterior: `unknown` → `right_censored` só com registro que satisfaça R10.2–R10.4; `right_censored`/`unknown` → `observed` só com fim efetivamente observado, por exemplo ampliando o recorte.

## R11 — Exceção editorial com `display_end < phonetic_end_lower_bound`

Política escolhida, inequívoca: **a exceção é proibida em qualquer pacote aprovável de sincronização.**

1. `display_end < phonetic_end_lower_bound` faz a palavra desaparecer enquanto há evidência de voz ativa da ocorrência. Isso é contradição com a evidência, não variação de apresentação, e o preflight do pacote é `PREFLIGHT_BLOCKED` (R12).
2. A decisão editorial pode ser **registrada** como intenção (autoria, justificativa, versão, escopo e sinalização visual persistente), preservando integralmente estado fonético, limite inferior e evidência. Registrar a intenção não a torna aprovável: ela não gera `PREFLIGHT_PASS`, não é alinhamento correto, não valida o método e não libera `FINAL_EDIT_RENDER` como sincronização aprovada.
3. Uma prévia diagnóstica privada (`DIAGNOSTIC_PREVIEW`) pode exibir a exceção somente marcada como decisão editorial contraditória, com sinalização visual persistente junto à ocorrência declarando que a palavra sai da tela antes do fim da atividade vocal comprovada. Sem essa sinalização, nem a prévia diagnóstica é admissível.
4. Se Angelo aprovar algo nesse contexto, a aprovação vale somente para aquela decisão editorial naquele manifesto exato. Ela não altera a medição fonética, não converte o pacote em `SYNC_APPROVED` de sincronização correta, não aprova o método em geral e não dispensa novo teste se qualquer insumo mudar. Para liberar uma edit como sincronização aprovada, o caminho é corrigir `display_end` (ou o recorte/letra) em novo manifesto que satisfaça o preflight e obter aprovação explícita sobre esse novo manifesto.
5. Nenhum relatório, métrica ou fechamento pode contabilizar exceção editorial como acerto de sincronismo, sucesso do método ou evidência de validação.

Esta política substitui a leitura ambígua do item R8.2.5 do 3G-R3 ("salvo decisão explícita registrada como exceção"), que passa a valer apenas como registro de intenção nos termos acima, nunca como liberação.

## R12 — Estados canônicos do preflight e relação com `SYNC_APPROVED`

### R12.1 — Vocabulário normativo único

Os únicos identificadores normativos de estado do preflight são:

- `PREFLIGHT_PASS` — verificação técnica do pacote sem pendência bloqueante nem inconclusiva conhecida;
- `PREFLIGHT_INCONCLUSIVE` — pacote íntegro o bastante para prévia diagnóstica sinalizada, mas com incerteza/censura/curadoria que impede tratá-lo como sincronização comprovada;
- `PREFLIGHT_BLOCKED` — violação, contradição, evidência insuficiente ou pacote incompleto; não é enviável como aprovável.

`PASS`, `INCONCLUSIVE` e `BLOCKED` abreviados, onde aparecerem em prosa ou em documentos históricos, são abreviações não executáveis, nunca estados de máquina, e devem ser lidos como referência informal aos identificadores canônicos acima. Nenhum documento normativo novo pode introduzir outro identificador de preflight sem adendo que o defina e mapeie.

### R12.2 — Mapeamento de todos os casos

| Caso | Estado canônico |
|---|---|
| Fim vocal observado dentro do recorte, pacote íntegro | `PREFLIGHT_PASS` |
| Silêncio/cauda após fim vocal observado, palavra encerrando no fim derivado (mais *hold* declarado) | `PREFLIGHT_PASS` |
| `right_censored` com evidência R10 completa e curadoria de apresentação explícita e sinalizada | `PREFLIGHT_INCONCLUSIVE` |
| `right_censored` sem decisão de apresentação defensável, sem sinalização, ou censura apresentada como medição | `PREFLIGHT_BLOCKED` |
| `right_censored` alegado sem evidência que satisfaça R10 (na verdade `unknown`) | `PREFLIGHT_BLOCKED` se apresentado como censura provada; reclassificado `unknown`, vale a linha seguinte |
| `unknown` com curadoria explícita, sinalizada e limitação visível | `PREFLIGHT_INCONCLUSIVE` |
| `unknown` sem curadoria defensável, ou recorte cortando frase que deveria fechar | `PREFLIGHT_BLOCKED` |
| Só candidato de silêncio, sem fim vocal observado defensável | `PREFLIGHT_INCONCLUSIVE` |
| Fim desconhecido com duração visual curada e sinalizada | `PREFLIGHT_INCONCLUSIVE` |
| Exceção editorial `display_end < phonetic_end_lower_bound` (R11) | `PREFLIGHT_BLOCKED` para pacote aprovável; prévia diagnóstica privada sinalizada é o máximo admissível |
| Canto posterior sem guarda / letra que não cobre o canto do recorte | `PREFLIGHT_BLOCKED` |
| Violação de invariante (sobreposição, `display_end > terminal_boundary`, cópia automática do teto, legenda como evidência) | `PREFLIGHT_BLOCKED` |
| Ocorrência única no recorte | Conforme o caso correspondente acima; ser única não cria estado próprio |

Reentrada após `PREFLIGHT_INCONCLUSIVE` ou `PREFLIGHT_BLOCKED` exige novo manifesto e novo preflight, preservando o anterior: ampliar o recorte, obter evidência que satisfaça R10, incluir guarda, encurtar o recorte, corrigir `display_end` ou registrar curadoria sinalizada quando ela for o caminho.

### R12.3 — Separação preflight × aprovação de Angelo

- Preflight é **verificação técnica do pacote** (integridade, invariantes, evidência, sinalização). Não julga se a sincronização "ficou boa" de ouvido.
- `SYNC_APPROVED` é **decisão explícita de Angelo** sobre o manifesto exato do teste pré-edit, nos termos da Fase 3F. Silêncio e ambiguidade não aprovam.
- `PREFLIGHT_PASS` **não** aprova sincronismo, não substitui `SYNC_APPROVED` e não libera edit sozinho. Um pacote tecnicamente íntegro ainda precisa do ouvido e da aprovação de Angelo.
- `PREFLIGHT_INCONCLUSIVE` permite no máximo prévia diagnóstica privada e sinalizada para julgamento; **não** libera `FINAL_EDIT_RENDER`. Se Angelo aprovar uma decisão de apresentação inconclusiva, a aprovação vale só para aquela decisão naquele manifesto e não a converte em sincronização comprovada.
- `PREFLIGHT_BLOCKED` **não** pode ser enviado como pacote aprovável, não recebe `SYNC_APPROVED` de sincronização e não libera render final. Corrigir exige novo manifesto.
- Qualquer mutação de letra, tempos, recorte, áudio, parâmetros, evidência ou decisão de apresentação invalida o resultado de preflight pertinente e qualquer aprovação vinculada, exigindo nova avaliação e, para edit, nova aprovação explícita sobre o novo manifesto.

## Casos de teste futuros (documentais, não executados)

Acrescentam-se/substituem-se no plano de testes futuros, sem execução nesta fase:

1. Suporte do último positivo alcança a borda com subjanela final positiva: `right_censored`, limite inferior derivado por R10.4, registro completo.
2. Timestamp representativo antes da borda, suporte truncado terminando na borda e semântica de intervalo válida: `right_censored` aceito; mesmo caso com janela só agregada: `unknown`.
3. Último positivo termina antes da borda, por qualquer distância: `unknown`, sem limite inferior, sem tolerância de proximidade.
4. Evidência negativa/conflitante após o último positivo, atribuição ambígua ou incerteza que apaga o instante provado: `unknown` (ou `observed`, se o fim foi observado).
5. Legenda/`display_end`/`terminal_boundary` oferecidos como evidência de atividade: rejeitados; estado não promovido.
6. Exceção editorial `display_end < phonetic_end_lower_bound`: pacote aprovável `PREFLIGHT_BLOCKED`; prévia diagnóstica só sinalizada; aprovação editorial não gera `SYNC_APPROVED` de sincronização nem `FINAL_EDIT_RENDER`.
7. Vocabulário: qualquer estado de preflight fora de `PREFLIGHT_PASS`/`PREFLIGHT_INCONCLUSIVE`/`PREFLIGHT_BLOCKED` em documento normativo é rejeitado; abreviações em prosa não são estados.
8. `PREFLIGHT_PASS` sem aprovação de Angelo não libera edit; `PREFLIGHT_INCONCLUSIVE` não libera `FINAL_EDIT_RENDER`; `PREFLIGHT_BLOCKED` não é enviável como aprovável; mutação de manifesto invalida preflight e aprovação.
9. Regressões "a flor" e "único" continuam bloqueadas/inconclusivas conforme o caso, sem exceção nova.

Nenhum desses testes foi executado; são contratos para implementação/validação futuras, que exigem autorização própria.

## Observação, contrato, teste e garantia

- **Observação qualitativa**: os pilotos aprovados por Angelo em três vozes sustentam a utilidade do método assistido de palavras e expuseram as falhas de cobertura/repetição e de fronteira terminal. Nenhum piloto mediu censura à direita com o registro R10, e nenhuma observação aqui prova comportamento geral.
- **Contrato especificado**: critério de evidência e cobertura da borda para `right_censored` versus `unknown` (R10), proibição da exceção editorial contraditória em pacote aprovável (R11) e vocabulário canônico do preflight separado de `SYNC_APPROVED` (R12), somados a Fase 3G + 3G-R1 + 3G-R2 + 3G-R3.
- **Teste automatizado executado**: nenhum, para estes contratos.
- **Garantia implementada**: nenhuma. Trava, preflight e gate seguem manuais/documentais; este adendo não implementa bloqueio automático em código nem aprova gate algum.

## Limites e parada

- Este adendo é documental: não implementa evidência de censura, preflight, gate, prévia ou render; o checklist atual continua manual.
- Não aprova REQ-SIN-06 nem G1/G2/G3; não valida sílaba fonética nem acurácia estatística; E4 humano REV2 inalterado; nenhuma tolerância nova fixada.
- Nenhuma nova música, teste, prévia, vídeo ou edit está autorizada por esta fase; 3G-R5 não é iniciada. A regra pré-edit continua obrigatória para a próxima edit solicitada.
- Parado para revisão independente. Arquitetura, implementação e qualquer produção audiovisual exigem decisão e autorização próprias, que este documento não concede.
