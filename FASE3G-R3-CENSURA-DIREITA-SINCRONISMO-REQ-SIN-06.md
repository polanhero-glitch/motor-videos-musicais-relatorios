# Fase 3G-R3 — Censura à direita do fim fonético e linha R12 da matriz (REQ-SIN-06)

Data: 2026-12-15. Escopo exclusivamente documental, conforme parecer independente da Fase 3G-R2 (`8177e1d`, ressalvas R8–R9) e instrução da Fase 3G-R3 (`a3416e7`). Nenhum código foi escrito, alterado ou executado; nenhum áudio foi aberto, ouvido, copiado, hasheado ou processado; nenhum teste, prévia, vídeo ou edit foi gerado; nada foi baixado, instalado ou gasto. Nenhuma arquitetura ou framework é escolhido aqui.

Este adendo fecha as ressalvas R8 e R9 e prevalece sobre a [Fase 3G](FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), o [adendo 3G-R1](FASE3G-R1-CORRECOES-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md) e o [adendo 3G-R2](FASE3G-R2-FRONTEIRA-TERMINAL-SINCRONISMO-REQ-SIN-06.md) onde divergirem, em especial sobre o estado genérico `censored` do 3G-R2. Fase 3G, 3G-R1 e 3G-R2 são preservadas integralmente como histórico, sem reescrita. A [matriz de rastreabilidade](FASE3G-MATRIZ-RASTREABILIDADE-SINCRONISMO-REQ-SIN-06.md) (linha normativa R12 corrigida, antiga preservada em histórico identificável), o [fechamento da Fase 3G](FECHAMENTO-FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), o README, o estado atual e o Plano-mestre foram atualizados na mesma entrega, sobre as versões remotas mais recentes, sem apagar o histórico.

Regra permanente ativa e inalterada: antes de toda edit, teste de sincronia com áudio da música/gravação/trecho exatos enviado a Angelo; edit só após aprovação explícita dele, vinculada ao manifesto exato. Silêncio não aprova. Nada aqui reinterpreta aprovações anteriores de Angelo nem muda o escopo.

## R8.1 — Três estados do fim fonético, mutuamente exclusivos

A 3G-R2 separou `terminal_boundary` (teto imposto por guarda ou fim do recorte), `phonetic_end` (fim vocal) e `display_end` (fim visual), mas tratava toda observação cortada pela borda como um único estado `censored`. Isso mistura duas situações diferentes: saber que a voz ainda estava ativa quando o recorte acabou, e simplesmente não saber. A partir deste adendo, o fim fonético de cada ocorrência tem exatamente um de três estados:

| Estado | Significado | `phonetic_end` | `phonetic_end_lower_bound` |
|---|---|---|---|
| **`observed`** | O fim vocal foi observado dentro do recorte | Valor pontual, com origem, timebase/unidade e incerteza quando houver | Não se aplica (nulo, com motivo `not_applicable_observed`) |
| **`right_censored`** | A voz foi observada ativa até a borda do recorte; o fim exato está fora da janela observável | `null` — nunca preenchido por conveniência | **Obrigatório**: último instante em que a atividade vocal foi efetivamente observada, com timebase/unidade, origem, incerteza e evidência |
| **`unknown`** | O fim não foi observado e não há evidência de atividade vocal na borda | `null` | `null` — proibido fabricar limite inferior |

Regras de representação:

1. **`right_censored` é censura à direita, no sentido estatístico**: a observação prova apenas que a voz permaneceu ativa pelo menos até `phonetic_end_lower_bound`; não informa quando terminou depois dele, nem que terminou na borda, nem qualquer duração total. Qualquer leitura do tipo "a palavra durou até o fim do recorte" a partir de `right_censored` é inválida.
2. **O limite inferior é uma observação, não um teto disfarçado.** `phonetic_end_lower_bound` registra o último instante com evidência de atividade vocal daquela ocorrência (descritor acústico nomeado, escuta/curadoria humana ou adjudicação, com proveniência do 3G-R1 R4), na mesma timebase declarada do manifesto, com incerteza quando houver. Ele pode ser anterior à borda (última janela analisável, margem de análise, incerteza de fronteira) e nunca pode ser posterior a ela: `phonetic_end_lower_bound <= terminal_boundary`. Igualdade numérica com a borda só existe se a evidência realmente alcançar a borda, e mesmo assim os campos permanecem distintos, com origens distintas.
3. **`unknown` não herda nada.** Sem evidência de atividade na borda — palavra cortada em trecho sem análise defensável, evidência conflitante não resolvida, ausência de observação — o estado é `unknown`, `phonetic_end` e `phonetic_end_lower_bound` são ambos nulos, e o motivo da ausência é registrado. Promover `unknown` a `right_censored` sem evidência nova versionada é violação de contrato.
4. **A legenda nunca comprova atividade vocal.** Duração visual, *hold* declarado, curadoria de apresentação, `display_end` ou `terminal_boundary` não são evidência de que a voz estava ativa em instante algum. A seta de derivação é única: evidência acústica/humana → estado do fim fonético → decisão de apresentação. Inverter essa seta, em qualquer campo, bloqueia o preflight.
5. **Transições de estado exigem evidência nova e novo manifesto.** `unknown` → `right_censored` ou `right_censored`/`unknown` → `observed` (por exemplo, ampliando o recorte) só acontecem com observação nova registrada; o manifesto anterior, com seu estado, é preservado. Nenhuma transição apaga censura histórica.

## R8.2 — As três grandezas continuam independentes

`terminal_boundary`, o par (`phonetic_end`, `phonetic_end_lower_bound`) com seu estado, e `display_end` são valores independentes, cada um com origem, entradas e versão próprios, como na 3G-R2:

1. `display_start < display_end <= terminal_boundary`, sempre que `display_end` existir; e `display_end <= next_start` para as demais ocorrências.
2. **Proibição mantida e reforçada:** é proibida a atribuição automática `display_end = terminal_boundary` por censura à direita, por `unknown`, por ausência de guarda ou por fim do recorte. `right_censored` descreve o que se sabe da voz; não torna correta nenhuma duração visual.
3. A igualdade `display_end = terminal_boundary` só pode existir como **decisão de apresentação explicitamente curada**, com proveniência, justificativa e sinalização visual persistente enquanto a ocorrência estiver na tela (rótulo junto à palavra e/ou à barra de tempos, declarando que o fim fonético não foi medido). Igualdade sem esse registro é violação de invariante e bloqueia o preflight.
4. Se o estado é `observed`, qualquer `display_end` posterior a `phonetic_end` é *hold* de apresentação e só existe declarado, com magnitude e justificativa, limitado por `terminal_boundary`. Silêncio, cauda instrumental ou sobra de recorte nunca geram *hold* por inferência.
5. Se o estado é `right_censored`, um `display_end` curado anterior a `phonetic_end_lower_bound` é contraditório com a evidência (a palavra sumiria enquanto a voz comprovadamente continua) e bloqueia o preflight, salvo decisão explícita registrada como exceção de apresentação — que continua sem alterar o estado fonético. Um `display_end` curado entre o limite inferior e `terminal_boundary` é decisão de apresentação sobre trecho não observado, e deve ser sinalizado como tal.
6. Se o estado é `unknown`, não há âncora fonética para `display_end`: duração visual só por curadoria explícita e sinalizada, nunca apresentada como fim fonético nem como sucesso do método.
7. Nenhum dos valores pode ser copiado para outro campo sem derivação registrada; auditoria deve reconstruir separadamente o que foi imposto pelo recorte/guarda, o que foi observado da voz (incluindo até onde a observação alcança) e o que foi decidido para a tela.

## R8.3 — Regra por caso, preflight e prévia diagnóstica

| Caso | Estado do fim fonético | `display_end` | Preflight / prévia |
|---|---|---|---|
| **Fim vocal observado dentro do recorte** (com ou sem silêncio/cauda depois) | `observed`, valor pontual com origem/incerteza | Derivado de `phonetic_end`, mais *hold* apenas se declarado; nunca acompanha silêncio/cauda até a borda | `PASS` se o restante do pacote estiver íntegro |
| **Voz ativa até a borda** (palavra prolongada cortada pelo fim do recorte, com evidência de atividade até a borda) | `right_censored`, `phonetic_end` nulo, `phonetic_end_lower_bound` obrigatório com evidência | Sem base automática: nulo, salvo curadoria explícita e sinalizada (R8.2.3/5); nunca igual ao teto por padrão | `PREFLIGHT_INCONCLUSIVE` com curadoria sinalizada — prévia diagnóstica privada admissível com rótulo persistente de fim não medido; `PREFLIGHT_BLOCKED` sem decisão defensável ou se a censura for apresentada como medição |
| **Palavra cortada sem evidência de atividade na borda** | `unknown`, ambos os campos nulos, motivo registrado; proibido fabricar limite inferior | Só por curadoria explícita e sinalizada; sem curadoria, nulo | `PREFLIGHT_INCONCLUSIVE` com curadoria sinalizada e limitação visível na prévia; `PREFLIGHT_BLOCKED` sem curadoria defensável, ou se o recorte corta frase que deveria fechar |
| **Silêncio ou cauda instrumental/pós-vocal depois da última palavra** | `observed` se o fim vocal foi observado antes do silêncio; o início do silêncio é candidato acústico, não prova automática. Sem observação defensável, `unknown` | Encerra no fim vocal derivado (mais *hold* declarado); nunca prolonga pelo silêncio/cauda | `PASS` com fim observado; `INCONCLUSIVE` se só houver candidato de silêncio |
| **Fim desconhecido com duração visual curada** | `unknown` (ou `right_censored` se houver evidência até a borda — aí vale a linha correspondente) | Curadoria de apresentação registrada e sinalizada; proveniência distingue curadoria de observação | `PREFLIGHT_INCONCLUSIVE`; aprovação de Angelo vale só para aquela decisão naquele manifesto |
| **Canto posterior sem guarda** | Não resolve a falta de cobertura, qualquer que seja o estado | Não derivável sem risco de sobreposição (regressão "único") | `PREFLIGHT_BLOCKED`: letra incompleta face ao canto do recorte; reentrada exige cobrir o canto com ocorrências/guardas e novo manifesto |
| **Ocorrência única no recorte** | `observed`, `right_censored` ou `unknown`, pelas mesmas regras | Mesma regra dos demais casos; ser única não cria exceção nem duração padrão | Conforme o caso correspondente |

Critérios de reentrada, sempre com novo manifesto e novo preflight, preservando o anterior: ampliar o recorte até observar o fim vocal (transição para `observed`); obter evidência de atividade até a borda (transição `unknown` → `right_censored`); incluir palavra-guarda cantada; encurtar o recorte para fechar após o fim observado; ou registrar curadoria de apresentação explícita e sinalizada quando ela for o caminho escolhido.

Prévia diagnóstica (`DIAGNOSTIC_PREVIEW`, 3G-R1 R2) com `right_censored` ou `unknown` só é admissível privada/local, marcada como teste diagnóstico não final e não publicável, com sinalização visual inequívoca e persistente de que o fim fonético não foi medido — e, em `right_censored`, de que a voz foi observada ativa até o limite inferior registrado, sem afirmar quando terminou. O julgamento de Angelo aprova, no máximo, aquela decisão de apresentação naquele manifesto exato; não transforma censura em ground truth, não valida o método em geral e não dispensa novo teste se letra, tempos, recorte, áudio ou parâmetros mudarem. Sem sinalização, a prévia com censura não é admissível como teste aprovável, e pacote `PREFLIGHT_BLOCKED` não é enviado como aprovável nem libera render final.

## R8.4 — Casos de teste futuros (documentais, não executados)

Acrescentam-se ao plano de testes futuros, sem execução nesta fase:

1. Voz ativa até a borda: estado `right_censored`, `phonetic_end` nulo, `phonetic_end_lower_bound` presente com origem/timebase/incerteza/evidência e `<= terminal_boundary`; nenhuma duração total inferida.
2. Palavra cortada sem evidência na borda: estado `unknown`, limite inferior nulo; tentativa de fabricar limite inferior é rejeitada.
3. Fim observado com silêncio longo depois: estado `observed`, palavra sai da tela no fim derivado, não no fim do recorte.
4. Cauda instrumental/reverb após o fim vocal: cauda não prolonga `display_end` sem *hold* declarado e não gera evidência de atividade.
5. Curadoria `display_end = terminal_boundary` em `right_censored`: só aceita com registro explícito, justificativa e sinalização visual persistente; sem registro, preflight bloqueado.
6. `display_end` curado anterior a `phonetic_end_lower_bound`: bloqueado como contradição com a evidência, salvo exceção de apresentação registrada que não altera o estado fonético.
7. Legenda longa sem evidência acústica: duração visual não promove `unknown` a `right_censored` nem cria limite inferior.
8. Transição `unknown` → `right_censored` e `right_censored` → `observed` por ampliação de recorte: exigem evidência nova, novo manifesto e preservação do estado anterior.
9. Canto posterior sem guarda e ocorrência única cortada/ativa na borda: mesmas regras, sem exceção.
10. Regressão: qualquer derivação automática de `display_end` a partir de censura, `unknown` ou fim do recorte é rejeitada pelo preflight.

Nenhum desses testes foi executado; são contratos para implementação/validação futuras, que exigem autorização própria.

## R9 — Linha normativa R12 da matriz corrigida

A linha principal R12 da [matriz de rastreabilidade](FASE3G-MATRIZ-RASTREABILIDADE-SINCRONISMO-REQ-SIN-06.md) foi reescrita nesta entrega para descrever as três grandezas (`terminal_boundary`; `phonetic_end`/`phonetic_end_lower_bound` com estados `observed`/`right_censored`/`unknown`; `display_end`), referenciar 3G-R2 e 3G-R3 (não apenas 3G-R1 R3), atualizar os casos de teste futuros e declarar "contrato especificado; garantia não implementada" e "nenhum teste automatizado executado". A linha antiga foi preservada em histórico identificável na própria matriz, sem manter duas linhas normativas conflitantes: vale a linha principal corrigida, complementada pelas seções de revisão 3G-R1/3G-R2/3G-R3.

## Observação, contrato, teste e garantia

- **Observação qualitativa**: nos pilotos aprovados por Angelo, a correção do "único" (Chico) mostrou a última palavra esticada sobre o verso seguinte por falta de cobertura/guarda, e o recorte Gal fechou sem sobreposições. Isso sustenta a necessidade das distinções; não prova comportamento geral nem mede censura à direita em caso algum.
- **Contrato especificado**: os três estados do fim fonético com limite inferior observado, a independência das três grandezas, a regra por caso, os estados de preflight, a sinalização de prévia e os casos futuros acima, somados a Fase 3G + 3G-R1 + 3G-R2.
- **Teste automatizado executado**: nenhum, para estes contratos.
- **Garantia implementada**: nenhuma. Trava, preflight e gate seguem manuais/documentais; este adendo não implementa bloqueio automático em código.

## Limites e parada

- Este adendo é documental: não implementa censura à direita, fronteira terminal, preflight, prévia, gate ou render; o checklist atual continua manual.
- Não aprova REQ-SIN-06 nem G1/G2/G3; não valida sílaba fonética nem acurácia estatística; E4 humano REV2 inalterado.
- Nenhuma nova música, teste, prévia, vídeo ou edit está autorizada por esta fase. A regra pré-edit continua obrigatória para a próxima edit solicitada.
- Parado para revisão independente. Arquitetura, implementação e qualquer produção audiovisual exigem decisão e autorização próprias, que este documento não concede.
