# Fase 3G-R2 — Fronteira terminal, fim fonético e fim visual (REQ-SIN-06)

Data: 2026-12-15. Escopo exclusivamente documental, conforme parecer independente da Fase 3G-R1 (`99c3d05`, ressalva R7) e instrução da Fase 3G-R2 (`365b81f`). Nenhum código foi escrito, alterado ou executado; nenhum áudio foi aberto, ouvido, copiado, hasheado ou processado; nenhum teste, prévia, vídeo ou edit foi gerado; nada foi baixado, instalado ou gasto. Nenhuma arquitetura ou framework é escolhido aqui.

Este adendo corrige pontualmente o item R3 do [adendo 3G-R1](FASE3G-R1-CORRECOES-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md) e prevalece sobre a [especificação histórica da Fase 3G](FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md) e sobre o 3G-R1 onde divergirem. Fase 3G e 3G-R1 são preservadas integralmente como histórico, sem reescrita. A [matriz de rastreabilidade](FASE3G-MATRIZ-RASTREABILIDADE-SINCRONISMO-REQ-SIN-06.md), o [fechamento da Fase 3G](FECHAMENTO-FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), o README, o estado atual e o Plano-mestre foram atualizados na mesma entrega, sem apagar o histórico.

Regra permanente ativa e inalterada: antes de toda edit, teste de sincronia com áudio da música/gravação/trecho exatos enviado a Angelo; edit só após aprovação explícita dele, vinculada ao manifesto exato. Silêncio não aprova.

## R7.1 — Três conceitos distintos, nenhum substitui o outro

Para a última ocorrência exibida (e, por consistência, para qualquer ocorrência cuja fronteira seguinte não seja uma ocorrência exibida), ficam definidos três valores separados, cada um com origem, entradas e versão próprios:

- **`terminal_boundary`** — limite superior de exibição, imposto de fora da palavra: `display_start` de uma palavra-guarda cantada válida após a última ocorrência exibida, ou o fim do recorte quando nada é cantado depois dentro dele. É um teto, não uma medição. Registra `origin` (`guard_display_start` com a sequência da guarda, ou `clip_end`) e nunca é, por si só, evidência de quando a voz terminou.
- **`phonetic_end`** — fim fonético/vocal efetivamente observado da ocorrência, quando observável, com origem declarada (estimativa acústica nomeada, curadoria humana ou adjudicação, conforme a proveniência do 3G-R1 R4) e incerteza quando houver. Pode ser `null` com estado explícito `censored` (a observação foi cortada pela borda do recorte) ou `unknown` (não foi possível observar). `null` nunca é preenchido por conveniência.
- **`display_end`** — fim visual da palavra na tela, derivado por regra de exibição versionada (`display_derivation`) ou por curadoria explícita (`human_curation`), sempre registrando entradas, regra/versão e justificativa quando houver decisão de apresentação. Pode ser `null` quando não houver base defensável (R7.3). `display_end` é uma decisão de apresentação ancorada em evidência; não é ground truth fonético.

Invariantes, em complemento a `display_end <= next_start` das demais ocorrências:

1. `display_start < display_end <= terminal_boundary`, sempre que `display_end` existir.
2. **Proibição central da R7:** é proibida a atribuição automática `display_end = terminal_boundary` apenas porque a ocorrência foi censurada, porque não há guarda ou porque o recorte terminou. Censura descreve falta de observação; não torna correta nenhuma duração visual.
3. Se `phonetic_end` foi observado, qualquer `display_end` posterior a ele é uma permanência de apresentação (*hold*) e só existe se declarada explicitamente pela regra versionada ou por curadoria, com magnitude e justificativa registradas e limitada por `terminal_boundary`. Silêncio, cauda instrumental ou sobra de recorte nunca geram *hold* por inferência.
4. Se `phonetic_end` é `censored`/`unknown`, igualdade numérica entre `display_end` e `terminal_boundary` só é admissível como decisão de apresentação explícita e curada — por exemplo, a edit termina junto com o recorte e a voz comprovadamente continua até a borda — registrada como tal, mantendo o estado censurado e a sinalização da R7.4. Igualdade sem esse registro é violação de invariante e bloqueia o preflight.
5. Nenhum dos três valores pode ser copiado para outro campo sem derivação registrada; auditoria deve conseguir distinguir, para cada ocorrência terminal, o que foi imposto pelo recorte/guarda, o que foi observado da voz e o que foi decidido para a tela.

## R7.2 — Regra por caso

| Caso | `terminal_boundary` | `phonetic_end` | `display_end` | Preflight |
|---|---|---|---|---|
| **Guarda cantada após a última exibida** | `display_start` da guarda | Observado ou censurado conforme a evidência, sem usar a guarda como fim fonético | Derivado da evidência da própria palavra, limitado pela guarda; nunca esticado até a guarda por padrão | `PASS` se o restante do pacote estiver íntegro |
| **Fim vocal observado antes do fim do recorte** | Fim do recorte (teto) | Valor observado, com origem e incerteza | Derivado de `phonetic_end`, mais *hold* apenas se declarado (R7.1.3) | `PASS` se o restante estiver íntegro |
| **Silêncio ou cauda instrumental depois da última palavra** | Fim do recorte (teto) | Valor observado antes do silêncio, se observável; o início do silêncio é candidato acústico, não prova automática de fim fonético | Encerra no fim vocal derivado (mais *hold* declarado, se houver); **nunca** acompanha o silêncio/cauda até o fim do recorte | `PASS` com fim observado; `INCONCLUSIVE` se só houver candidato de silêncio sem observação defensável |
| **Palavra cortada pela borda do recorte** | Fim do recorte (teto) | `null`, estado `censored`, motivo “borda do recorte” | Sem base automática: `null`, salvo decisão de apresentação explícita e curada (R7.1.4) com sinalização | `INCONCLUSIVE` com decisão curada e sinalizada; `BLOCKED` sem decisão defensável ou se o recorte corta uma frase que deveria fechar |
| **Canto posterior sem guarda** | Não estabelecível de forma válida | Não resolve a falta de cobertura | Não derivável sem risco de sobreposição (regressão “único”) | `BLOCKED`: letra incompleta face ao canto do recorte; reentrada exige cobrir o canto com ocorrências/guardas e novo manifesto |
| **Ocorrência única no recorte** | Guarda ou fim do recorte, como nos demais casos | Observado, censurado ou desconhecido, como nos demais casos | Mesma regra dos demais casos; ser a única ocorrência não cria exceção nem duração padrão | Conforme o caso correspondente acima |
| **Fim fonético desconhecido, mas é preciso definir duração visual** | Guarda ou fim do recorte (teto) | `null`, estado `unknown` ou `censored` | Só por curadoria explícita de apresentação, registrada e sinalizada; proibido inventar timestamp e apresentá-lo como fim fonético ou como sucesso do método | `INCONCLUSIVE` com curadoria sinalizada; `BLOCKED` sem curadoria defensável |

Em todos os casos, a ausência de guarda não é defeito por si só; o defeito é converter ausência de observação em duração visual silenciosa. Recorte bem escolhido — terminando após o fim vocal observado, com silêncio/cauda declarados, ou incluindo guarda — continua sendo a forma preferida de fechar a fronteira terminal.

## R7.3 — Sem base defensável: estado explícito e reentrada

Quando não houver base suficiente para um `display_end` defensável, `display_end` permanece `null` e o preflight (3G-R1 R5) assume estado explícito:

- **`PREFLIGHT_INCONCLUSIVE`**: pacote completo e sem bloqueio duro, mas a fronteira terminal depende de decisão de apresentação curada e sinalizada, ou o fim fonético é censurado/desconhecido com duração visual curada. Pode ser enviado a Angelo somente com a limitação visível (R7.4), para ele julgar; nunca é convertido em aprovação automática, e a aprovação dele vale apenas para aquele manifesto e aquela decisão de apresentação declarada.
- **`PREFLIGHT_BLOCKED`**: canto posterior sem guarda, letra que não cobre o canto do recorte, `display_end` automático igual a `terminal_boundary` sem registro curado, violação de invariante, palavra cortada sem decisão defensável, ou qualquer tentativa de apresentar censura como medição. Pacote bloqueado não é enviado como aprovável e não libera prévia aprovável nem render final.

Critérios de reentrada, sempre com novo manifesto e novo preflight, preservando o anterior: ampliar o recorte até observar o fim vocal; incluir palavra-guarda cantada; encurtar o recorte para fechar após o fim observado; obter observação/curadoria defensável do fim; ou registrar decisão de apresentação explícita e sinalizada quando ela for o caminho escolhido. Nenhuma reentrada apaga o estado censurado/desconhecido do manifesto anterior.

## R7.4 — Prévia diagnóstica com censura ou inconclusão

Uma `DIAGNOSTIC_PREVIEW` (3G-R1 R2) com fronteira terminal censurada/inconclusiva só é admissível se todas as condições valerem:

1. O manifesto declara `phonetic_end` censurado/desconhecido, a origem de `terminal_boundary` e a derivação/curadoria de `display_end`, sem apresentar nenhum deles como fim fonético medido.
2. A prévia exibe, de forma inequívoca e persistente enquanto a ocorrência terminal estiver na tela (rótulo junto à palavra e/ou à barra de tempos), que o fim fonético não foi medido e que o limite exibido é decisão de apresentação. Etiqueta apenas nos metadados não basta.
3. A prévia permanece privada/local, marcada como teste diagnóstico, não final e não publicável; não concede licença, distribuição nem aprovação visual.
4. O julgamento de Angelo sobre essa prévia aprova, no máximo, aquela decisão de apresentação naquele manifesto exato; não transforma censura em ground truth, não valida o método em geral e não dispensa novo teste se letra, tempos, recorte, áudio ou parâmetros mudarem.

Sem sinalização visual, a prévia com censura não é admissível como teste aprovável.

## R7.5 — Casos de teste futuros (documentais, não executados)

Acrescentam-se ao plano de testes futuros, sem execução nesta fase:

1. Guarda válida: `display_end` derivado da palavra e limitado pela guarda, sem esticar até ela.
2. Fim vocal observado com silêncio longo depois: palavra sai da tela no fim derivado, não no fim do recorte.
3. Cauda instrumental/reverb após o fim vocal: cauda não prolonga `display_end` sem *hold* declarado.
4. Palavra cortada pela borda, sem curadoria: `phonetic_end` censurado, `display_end` nulo, preflight bloqueado/inconclusivo conforme R7.3, nenhum timestamp inventado.
5. Palavra cortada com decisão de apresentação curada e sinalizada: igualdade com `terminal_boundary` só com registro explícito e rótulo visual na prévia.
6. Canto posterior sem guarda: bloqueio, mesmo que os demais tempos pareçam bons.
7. Ocorrência única com silêncio posterior e ocorrência única cortada: mesmas regras, sem exceção.
8. Fim fonético desconhecido com duração visual curada: proveniência distingue curadoria de observação; auditoria reconstrói os três valores separadamente.
9. Regressão: qualquer derivação que produza `display_end = terminal_boundary` automaticamente por censura deve ser rejeitada pelo preflight.

Nenhum desses testes foi executado; são contratos para implementação/validação futuras, que exigem autorização própria.

## R7.6 — Observação, contrato, teste e garantia

- **Observação qualitativa**: nos pilotos aprovados por Angelo, a correção do “único” (Chico) mostrou a última palavra esticada sobre o verso seguinte por falta de cobertura/guarda, e o recorte Gal fechou sem sobreposições. Isso sustenta a necessidade da distinção; não prova comportamento geral.
- **Contrato especificado**: os três conceitos, invariantes, regra por caso, estados de preflight, sinalização de prévia e casos futuros acima, somados a Fase 3G + 3G-R1.
- **Teste automatizado executado**: nenhum, para estes contratos.
- **Garantia implementada**: nenhuma. Trava, preflight e gate seguem manuais/documentais; este adendo não implementa bloqueio automático em código.

## Limites e parada

- Este adendo é documental: não implementa fronteira terminal, preflight, prévia, gate ou render; o checklist atual continua manual.
- Não aprova REQ-SIN-06 nem G1/G2/G3; não valida sílaba fonética nem acurácia estatística; E4 humano REV2 inalterado.
- Nenhuma nova música, teste, prévia, vídeo ou edit está autorizada por esta fase. A regra pré-edit continua obrigatória para a próxima edit solicitada.
- Parado para revisão independente. Arquitetura, implementação e qualquer produção audiovisual exigem decisão e autorização próprias, que este documento não concede.
