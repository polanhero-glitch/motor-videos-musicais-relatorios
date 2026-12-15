# Instrução à Muse — Fase 3G-R6: cenários sintéticos e critérios de conformidade

Data: 15/12/2026. Autorização: Angelo disse “Ok, sigam” à proposta 3G-R6 sem contratação. Esta instrução autoriza **somente a preparação documental descrita abaixo**.

## 1. Objetivo

Converter os contratos documentais 3G + 3G-R1–R5 em uma matriz de cenários sintéticos, resultados esperados e oráculos de aceitação, de modo que uma futura implementação possa ser testada sem ambiguidades. Não escolher arquitetura nem implementar.

## 2. Interpretação da orientação de Angelo sobre medição

Angelo informou que a Muse fará a medição como já vem fazendo e que os testes enviados estavam muito bons. Registrar isso como avaliação positiva do trabalho de medição/diagnóstico já realizado, **não** como prova de validação independente, ground truth humano, aprovação de REQ-SIN-06/G1/G2/G3 ou autorização genérica para novos áudios, gravações, trechos, stems, modelos, vídeos ou edits.

Qualquer medição audiovisual continua limitada às autorizações específicas já concedidas e à regra permanente pré-edit: antes de cada edit, enviar o teste de sincronismo com a gravação/edição/trecho/letra exatos e aguardar aprovação explícita de Angelo para aquele manifesto. Esta Fase 3G-R6 não exige nem autoriza nova medição de áudio.

## 3. Escopo autorizado

Preparar apenas documentos, tabelas e exemplos artificiais, sem dados de músicas ou gravações reais:

1. **Manifesto e aprovação:** manifesto imutável `M`; evento de aprovação `A` append-only; `manifest_hash`; vínculo inequívoco entre aprovação e manifesto; revisão gera novo manifesto e novo evento, preservando o histórico.
2. **Mutação e invalidação:** alteração de fonte, gravação, edição, trecho, letra, normalização, parâmetros, versão de método, timebase, evidência, curadoria ou derivação; identificar exatamente quais artefatos e estados ficam inválidos e quais precisam ser refeitos.
3. **Preflight e aprovação:** tabelar `PREFLIGHT_PASS`, `PREFLIGHT_INCONCLUSIVE`, `PREFLIGHT_BLOCKED` e `SYNC_APPROVED` como conceitos distintos. Demonstrar que `PASS` não aprova sincronismo; `SYNC_APPROVED` exige decisão explícita de Angelo sobre o manifesto exato; mudança do manifesto invalida a aprovação pertinente.
4. **Censura à direita:** exemplos de suporte positivo que alcança a borda, lacuna, evidência negativa posterior, conflito, janela agregada sem suporte válido, ocorrência desconhecida e limite que não pode ser provado. Aplicar R10–R12 sem criar tolerâncias.
5. **Incerteza temporal:** margem residual determinística válida; margem probabilística calibrada e rotulada; margem ausente, nula sem justificativa, negativa, não finita, incompatível, não calibrada, componente omitido, dupla contagem e margem que apaga o intervalo positivo. Aplicar R13.2–R13.7; nunca preencher desconhecido com zero.
6. **Exceção editorial:** `display_end` anterior a `phonetic_end_lower_bound`; registrar intenção editorial sem tratá-la como verdade fonética, `PREFLIGHT_PASS`, `SYNC_APPROVED` ou liberação de render final.
7. **Preview e render:** `DIAGNOSTIC_PREVIEW` privado e não final; `FINAL_EDIT_RENDER` só depois da aprovação de sincronismo para o manifesto exato e dos gates independentes de direitos, visuais e publicação. Nenhuma aprovação de sincronismo concede direitos de distribuição.
8. **Casos-limite e combinações:** repetição/ocorrência omitida, letra que não cobre o recorte, evento terminal, ausência de evidência, conflito entre fontes, conversão de timebase e mudança de versão; indicar quando o resultado correto é bloqueado ou inconclusivo.

## 4. Formato obrigatório de cada cenário

Cada cenário deve conter: ID estável; requisito/contrato de origem; objetivo; pré-condições; manifesto sintético e entradas mínimas; ação hipotética (sem executar); resultado esperado; estado esperado; artefatos que devem permanecer imutáveis; invalidações esperadas; justificativa rastreável; classe positiva/negativa/inconclusiva; risco de falso PASS; e critério objetivo de aceitação.

Separar claramente **exemplo ilustrativo**, **oráculo especificado**, **teste automatizado executado** e **garantia implementada**. Nesta fase só os dois primeiros podem existir. Não escrever que um contrato passou em teste.

## 5. Entregáveis

- `MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md` — cenários sintéticos com rastreabilidade.
- `ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md` — regras decisórias, invariantes, precedência e critérios de bloqueio/inconclusão.
- `FECHAMENTO-FASE3G-R6-CONFORMIDADE-DOCUMENTAL.md` — resumo de cobertura, lacunas, conflitos encontrados e questões que exigem decisão de Angelo.
- Atualizar README, estado atual e Plano-mestre; preservar documentos históricos e não sobrescrever adendos anteriores.

## 6. Verificações de qualidade antes de entregar

- Cobrir cada contrato R1–R13 e R10–R12, sem deixar requisito sem cenário ou justificar explicitamente por que não se aplica.
- Incluir casos positivos, negativos, inconclusivos, mutação de manifesto, falha segura e regressões conhecidas.
- Verificar consistência entre matriz, oráculos, estado atual e Plano-mestre.
- Garantir que nenhum cenário use dados, timestamps ou áudio reais; não reclassificar as quatro referências humanas conhecidas como cegas.
- Não transformar opinião positiva sobre os testes anteriores em validação estatística ou aprovação formal de gates.

## 7. Proibições

Sem contratação, cotação, contato, consulta a prestadores, formulário, cadastro, envio de material, gasto ou compromisso. Sem áudio, música, letra protegida, stem, gravação, vídeo, prévia ou edit; sem abrir, ouvir, copiar, extrair, hashear, transcodificar ou processar áudio. Sem download/instalação, serviço externo, modelo novo, código, protótipo, arquitetura, implementação, execução de testes automatizados ou benchmark. Não alterar E4 humano REV2. Não iniciar 3G-R7 nem qualquer fase posterior.

## 8. Parada

Após publicar os três entregáveis e atualizar README/estado/Plano-mestre, parar para revisão independente e decisão de Angelo. Esta autorização não permite que a Muse avance automaticamente para arquitetura, implementação, teste executado, medição adicional ou edição.

## 9. Estado de validação

REQ-SIN-06 e G1/G2/G3 permanecem pendentes. Precisão independente continua não demonstrada; a referência N=4 conhecida/contaminada não é conjunto cego. E4 humano REV2 permanece intacto. A regra permanente pré-edit continua ativa.