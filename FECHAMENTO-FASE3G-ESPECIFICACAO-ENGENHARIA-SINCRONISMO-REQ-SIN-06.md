# Fechamento — Fase 3G: especificação de engenharia do sincronismo (REQ-SIN-06)

Data: 2026-12-15. Fase exclusivamente documental, conforme parecer `34a7377` e instrução `ebb2869`. Angelo delegou as decisões à equipe, com a regra permanente: teste de sincronia aprovado por ele antes de toda edit.

## Entregue

1. [Especificação de engenharia independente de tecnologia](FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md) — contrato de dados/proveniência por ocorrência (palavra, repetições, guardas, fronteiras tipadas, origem, incerteza, censura, conflito), manifesto imutável do teste pré-edit, pipeline conceitual com paradas, máquina de estados do gate, invariantes e falhas fail-closed, interfaces conceituais sincronização/timeline/tipografia/render e plano de testes futuro.
2. [Matriz de rastreabilidade](FASE3G-MATRIZ-RASTREABILIDADE-SINCRONISMO-REQ-SIN-06.md) — 20 requisitos ligados a contrato, evidência e limite, teste futuro, estado e decisão ainda necessária de Angelo.
3. README, estado atual e Plano-mestre atualizados sobre as versões remotas mais recentes, com snapshot vigente corrigido e histórico preservado.

## O que a especificação fixa

- Método aprovado por Angelo em três vozes é evidência qualitativa de sincronização assistida de **palavras**; sílaba fonética continua não demonstrada e nunca nasce de divisão ortográfica/proporcional.
- Letra tem de cobrir tudo o que é cantado no recorte, repetições e palavras-guarda incluídas (lições “a flor” e “único”).
- Baseline automático imutável; curadoria humana em camadas versionadas; conflito e incerteza preservados.
- Score CTC e divergência mixagem×stem são sinais de revisão, não verdade nem seleção automática.
- Aprovação pré-edit aponta para o manifesto completo; mutação de insumo invalida e volta a `SYNC_TEST_PENDING`; silêncio e ambiguidade não aprovam.
- `display_end <= next_start` para todas as ocorrências, incluindo a última exibida.
- Falha de evidência bloqueia para revisão; nunca correção silenciosa.

## Limites honestos

- Nenhuma arquitetura/framework escolhido; nenhum código escrito, alterado ou executado; trava automática continua não implementada (checklist manual).
- Nenhum áudio aberto/ouvido/copiado/hasheado/processado; nenhum stem, teste, vídeo ou edit gerado; nada baixado, instalado ou gasto; nenhum anotador contatado.
- Tolerâncias ±100 ms/±80 ms seguem propostas históricas não aprovadas; nenhuma tolerância nova foi fixada.
- REQ-SIN-06 e G1/G2/G3 continuam pendentes; E4 humano REV2 inalterado.
- Esta fase não autoriza implementação, nova música/teste/vídeo/edit, corpus ou validação humana.

Parado para revisão independente e decisão de Angelo.

## Adendo de fechamento — Fase 3G-R2 (15/12/2026)

A revisão independente da Fase 3G-R1 aprovou R1–R6 com a ressalva R7, fechada documentalmente pelo [adendo 3G-R2](FASE3G-R2-FRONTEIRA-TERMINAL-SINCRONISMO-REQ-SIN-06.md), sem reescrever os fatos históricos acima: `terminal_boundary`, `phonetic_end` e `display_end` são valores distintos, com origem/regra próprias; é proibido copiar automaticamente o limite do recorte/guarda para o fim visual só por censura ou fim do recorte, de modo que a última palavra sem guarda não permaneça na tela durante silêncio/cauda por inferência. Sem base defensável, `display_end` fica nulo e o preflight assume `PREFLIGHT_INCONCLUSIVE` ou `PREFLIGHT_BLOCKED` com reentrada por novo manifesto; prévia diagnóstica com censura exige sinalização visual inequívoca e permanece privada/local, não final e não publicável. Matriz atualizada preservando histórico. Nenhum teste foi executado e nenhuma garantia foi implementada; trava/gate seguem manuais. REQ-SIN-06/G1/G2/G3 pendentes; parado para revisão independente.

## Adendo de fechamento — Fase 3G-R3 (15/12/2026)

A revisão independente da Fase 3G-R2 aprovou a fronteira terminal com as ressalvas R8–R9, fechadas documentalmente pelo [adendo 3G-R3](FASE3G-R3-CENSURA-DIREITA-SINCRONISMO-REQ-SIN-06.md), sem reescrever os fatos históricos acima: o fim fonético passa a ter três estados mutuamente exclusivos — `observed` (valor pontual), `right_censored` (voz observada ativa até a borda, fim exato nulo e `phonetic_end_lower_bound` obrigatório com origem/timebase/incerteza/evidência, provando apenas atividade até o limite observado) e `unknown` (sem evidência de atividade na borda, nenhum limite inferior fabricado); a legenda nunca comprova atividade vocal. `terminal_boundary`, fim fonético e `display_end` seguem independentes, e `display_end = terminal_boundary` só existe como curadoria explícita, justificada e sinalizada visualmente de forma persistente. A linha normativa R12 da matriz foi corrigida na tabela principal (três grandezas, estados de censura, referências 3G-R2/3G-R3, casos futuros atualizados), com a linha antiga preservada só como histórico. Nenhum teste foi executado e nenhuma garantia foi implementada; trava/gate seguem manuais. REQ-SIN-06/G1/G2/G3 pendentes; parado para revisão independente.

## Adendo de fechamento — Fase 3G-R4 (15/12/2026)

A revisão independente da Fase 3G-R3 aprovou a censura à direita com as ressalvas R10–R12, fechadas documentalmente pelo [adendo 3G-R4](FASE3G-R4-EVIDENCIA-CENSURA-PREFLIGHT-REQ-SIN-06.md), sem reescrever os fatos históricos acima: `right_censored` passa a exigir evidência reproduzível cujo suporte temporal alcance a borda com semântica de intervalo válida, registro completo de método/suporte/timestamp representativo/último positivo/incerteza/atribuição e limite inferior derivado por regra; qualquer lacuna, janela apenas agregada, conflito ou ambiguidade obriga `unknown`, sem tolerância de proximidade inventada, e legenda/`display_end`/`terminal_boundary` nunca provam atividade vocal. A exceção editorial com `display_end` anterior ao limite inferior é proibida em pacote aprovável (`PREFLIGHT_BLOCKED`), admitida no máximo como intenção registrada em prévia diagnóstica privada sinalizada, sem jamais contar como alinhamento correto, validação do método, `SYNC_APPROVED` de sincronização ou liberação de `FINAL_EDIT_RENDER`. Os únicos estados normativos do preflight são `PREFLIGHT_PASS`, `PREFLIGHT_INCONCLUSIVE` e `PREFLIGHT_BLOCKED`, distintos de `SYNC_APPROVED`: pass não libera edit sozinho, inconclusivo não libera render final, bloqueado não é enviável como aprovável e mutação de manifesto invalida preflight/aprovação pertinentes. Matriz (linha normativa R12 e R14) atualizada preservando histórico. Observação qualitativa, contrato especificado, teste executado (nenhum) e garantia implementada (nenhuma) seguem separados; trava/preflight/gate manuais. REQ-SIN-06/G1/G2/G3 pendentes; parado para revisão independente.

## Adendo de fechamento — Fase 3G-R5 (15/12/2026)

A revisão independente da Fase 3G-R4 aprovou evidência de censura, exceção editorial e preflight canônico com a ressalva R13, fechada documentalmente pelo [adendo 3G-R5](FASE3G-R5-INCERTEZA-TEMPORAL-LIMITE-INFERIOR-REQ-SIN-06.md), sem reescrever os fatos históricos acima: `uncertainty_end` passa a ser margem temporal unilateral conservadora residual, com campo obrigatório completo e proveniência, e não desvio-padrão, erro médio, tolerância arbitrária nem resolução de quadro isolada. A margem é determinística ou probabilística calibrada e rotulada com cobertura — sem calibração evidenciada não sustenta limite nem garantia — e combina somente componentes residuais de timebase/conversão, janela/quadro, detecção, atribuição e curadoria, sem omissão nem dupla contagem silenciosa e sem subtrair de novo o que `support_end` já incorporou. Margem ausente, não quantificável, negativa, não finita, incompatível, não calibrada ou que apaga o intervalo positivo é desconhecida, nunca zero nem padrão: estado `unknown`, limite nulo e, se apresentada como `right_censored`, `PREFLIGHT_BLOCKED`; zero só com justificativa componente a componente. A fórmula de R10.4 é mantida com guardas ordenadas e derivação determinística para o mesmo manifesto, com arredondamentos conservadores e conversão de timebase rastreável. Matriz (linha normativa R12) atualizada preservando histórico; a ressalva R13 do parecer não se confunde com a linha R13 da matriz. Observação qualitativa, contrato especificado, teste executado (nenhum) e garantia implementada (nenhuma) seguem separados; nenhuma margem numérica foi fixada ou calibrada e trava/preflight/gate seguem manuais. REQ-SIN-06/G1/G2/G3 pendentes; parado para revisão independente.
