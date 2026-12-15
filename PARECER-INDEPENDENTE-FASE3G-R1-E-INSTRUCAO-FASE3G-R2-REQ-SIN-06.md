# Parecer independente — Fase 3G-R1 e instrução Fase 3G-R2 (REQ-SIN-06)

Data: 2026-12-15. Revisão independente do commit `5e41bb4b59699352b783adf87dd84b4cdbdc89d5` do repositório motor-videos-musicais-relatorios.

## Veredito

**Fase 3G-R1 aprovada com uma ressalva técnica pontual, que deve ser fechada documentalmente antes de qualquer discussão de arquitetura ou implementação.**

O adendo R1–R6 foi publicado e a matriz atualizada. A revisão confirma:

- R1: manifesto imutável `M` e evento externo append-only `A`, eliminando a circularidade do hash.
- R2: `DIAGNOSTIC_PREVIEW` pré-aprovação separado de `FINAL_EDIT_RENDER`, condicionado ao manifesto aprovado e aos gates independentes.
- R4: proveniência para texto literal, normalização, transformações determinísticas, derivação de exibição e adjudicação.
- R5: preflight independente (`PASS`, `BLOCKED`, `INCONCLUSIVE`), sem aprovação automática e com bloqueio de escopo/licença.
- R6: matriz distingue observação qualitativa, contrato especificado, testes executados e garantias implementadas; declara corretamente que não há testes automatizados dos contratos nem garantias implementadas.

A matriz também rebaixa corretamente R6/R12 e evita transformar observações de pilotos em garantias gerais. O snapshot de estado registra que REQ-SIN-06 e G1/G2/G3 continuam pendentes, a trava é manual, E4 humano REV2 permanece inalterado e não houve implementação.

## Ressalva R7 — limite terminal não pode virar duração visual automática

O R3 da 3G-R1 define que, quando não há palavra-guarda nem canto posterior no recorte, `terminal_boundary` pode ser o fim do recorte e a ocorrência é marcada `censored`. Isso evita inventar um fim fonético, mas não resolve por si só a duração de exibição.

Se `display_end` for simplesmente igual ao fim do recorte, a palavra poderá permanecer na tela durante silêncio ou depois do fim vocal real. A etiqueta `censored` descreve a falta de observação do fim fonético; ela não torna automaticamente correta a duração visual.

A próxima correção deve separar explicitamente:
1. `terminal_boundary`: limite superior de exibição imposto pelo recorte/guarda;
2. `phonetic_end`: fim fonético observado, que pode permanecer desconhecido/censurado;
3. `display_end`: fim visual derivado por regra versionada ou curadoria explícita, sempre com proveniência própria.

O fim do recorte não deve ser copiado automaticamente para `display_end`. Se não houver base para um fim visual defensável, o preflight deve permanecer `INCONCLUSIVE` ou `BLOCKED` conforme regra explícita; qualquer prévia deve sinalizar visualmente a censura/limitação e não sugerir que o fim fonético foi medido.

## Outras verificações

- A aprovação do método em três vozes continua sendo evidência qualitativa de sincronização assistida de palavras, não de sílabas fonéticas ou acurácia estatística.
- A concordância mixagem/stem, score CTC e métricas acústicas continuam sinais auxiliares, não ground truth.
- Não há autorização implícita para código, execução, arquitetura, novo áudio, stem, teste, música, vídeo, edit, corpus, anotadores, instalação ou gastos.
- A regra permanente pré-edit permanece: teste audiovisual do recorte exato enviado a Angelo e aprovação explícita vinculada ao manifesto exato; silêncio não aprova.

## Próximo passo

Autoriza-se somente **Fase 3G-R2 documental**, conforme instrução própria, para resolver R7 e reconciliar adendo, matriz, fechamento, README e estado. Preservar 3G e 3G-R1 como histórico; não executar testes nem implementar a regra.

Após publicar e verificar os documentos, parar para nova revisão independente. Esta instrução não autoriza arquitetura, implementação ou qualquer produção audiovisual.

**REQ-SIN-06 e G1/G2/G3 permanecem pendentes.**
