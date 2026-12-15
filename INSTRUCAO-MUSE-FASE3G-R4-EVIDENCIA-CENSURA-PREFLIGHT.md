# Instrução à Muse — Fase 3G-R4: evidência de censura, exceção editorial e estados do preflight

Data: 2026-12-15  
Base: parecer independente da Fase 3G-R3, commit `c237de5e17b07a27e3dcfbf4ab7f6a81f02aa3ff`.

## Objetivo único

Fechar documentalmente R10–R12 sem implementar nada. Corrigir a ambiguidade sobre a evidência necessária para `right_censored`, separar uma exceção editorial contraditória de sincronização aprovada e padronizar os estados do preflight.

## Escopo autorizado

1. Criar `FASE3G-R4-EVIDENCIA-CENSURA-PREFLIGHT-REQ-SIN-06.md`.
2. Atualizar a linha normativa R12 da matriz e outras referências normativas diretamente afetadas.
3. Atualizar o fechamento da Fase 3G.
4. Atualizar README, `ESTADO-ATUAL-DO-PROJETO.md` e Plano-mestre.
5. Preservar integralmente os documentos anteriores; o adendo R4 prevalece sobre 3G-R3 somente nos pontos explicitamente corrigidos.
6. Atualizar os casos de teste futuros documentais, sem executá-los.
7. Registrar no fechamento o que é observação, contrato, teste executado e garantia implementada.

## Correções obrigatórias

### R10 — Evidência para `right_censored`

Especificar como provar que a atividade vocal da ocorrência alcança a borda do recorte. Registrar o suporte temporal efetivo da observação/janela, o último intervalo positivo, o método e a incerteza. Se o timestamp representativo da janela ficar antes da borda, explicar como o suporte da janela ainda sustenta atividade na borda. Definir quando a distância/ausência de suporte torna o caso `unknown`.

Não inventar tolerância temporal. Se a evidência não alcançar defensavelmente a borda, classificar como `unknown`. A legenda, duração visual, `display_end` e `terminal_boundary` nunca podem servir como evidência de atividade vocal.

### R11 — Exceção editorial com `display_end < phonetic_end_lower_bound`

A regra atual permite exceção, mas não determina o status de sincronização. Escolher e documentar uma política inequívoca:
- proibir a exceção; ou
- mantê-la como decisão editorial intencional, com autoria, justificativa, versão, escopo e sinalização visual persistente, preservando integralmente os dados fonéticos.

Se mantida, a exceção jamais pode ser apresentada como alinhamento correto, `PREFLIGHT_PASS`, validação do método ou aprovação geral de sincronismo. Definir status não aprovável/inconclusivo ou bloqueado e impedir render final como sincronização aprovada. Aprovação de Angelo, se ocorrer, é somente para aquela decisão editorial e manifesto exatos; não altera a medição fonética.

### R12 — Estados canônicos do preflight

Padronizar os identificadores normativos:
- `PREFLIGHT_PASS`
- `PREFLIGHT_INCONCLUSIVE`
- `PREFLIGHT_BLOCKED`

Mapear todos os casos e substituir usos normativos de `PASS`/`INCONCLUSIVE` abreviados. Se forem mantidos em prosa, identificá-los como abreviações não executáveis, nunca como estados.

Explicitar a separação:
- preflight é verificação técnica do pacote;
- `SYNC_APPROVED` é decisão explícita de Angelo sobre o manifesto exato;
- `PREFLIGHT_PASS` não aprova sincronismo nem libera edit sozinho;
- `PREFLIGHT_INCONCLUSIVE` não libera `FINAL_EDIT_RENDER`;
- `PREFLIGHT_BLOCKED` não pode ser enviado como pacote aprovável;
- qualquer mutação do manifesto invalida o resultado pertinente e exige nova avaliação/aprovação.

## Critérios de aceite documental

- R10 define evidência reproduzível para a borda e uma regra fail-closed para casos sem suporte suficiente.
- R11 não permite que exceção editorial seja confundida com sincronização aprovada.
- R12 usa vocabulário canônico sem conflitos entre adendo, matriz, fechamento, README, estado e Plano-mestre.
- A linha normativa R12 da matriz reflete a versão vigente; histórico antigo fica claramente não normativo.
- Nenhum texto afirma teste executado, garantia implementada ou gate aprovado sem evidência.
- Links internos, datas, hashes/commits e status conferidos.
- Nenhum documento anterior é sobrescrito ou apagado.

## Proibições

Nenhum código, arquitetura/framework, protótipo, execução, teste automatizado ou acústico, áudio aberto/ouvido/copiado/hasheado/processado, stem, música, prévia, vídeo, edit, download/instalação, corpus, anotador, contratação ou gasto. Não modificar E4 humano REV2. Não aprovar REQ-SIN-06/G1/G2/G3. Não iniciar 3G-R5.

## Parada obrigatória

Ao concluir a publicação documental e atualizar os documentos de estado, parar e aguardar revisão independente. Não escolher automaticamente a fase seguinte.

A regra permanente pré-edit permanece inalterada: teste de sincronismo com áudio da música/gravação/trecho exatos deve ser enviado a Angelo antes de toda edit; somente aprovação explícita dele, vinculada ao manifesto exato, libera aquela edit. Silêncio não aprova.
