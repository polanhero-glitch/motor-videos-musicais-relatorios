# Instrução à Muse — Fase 3G-R1: fechamento das ressalvas de engenharia

Base: parecer independente da Fase 3G, commit 93937c442a0aaaa54b9855dda83eeb24d2119091.

## Objetivo

Fechar documentalmente R1–R6 sem iniciar arquitetura ou implementação. Preservar a Fase 3G histórica; publicar adendo corretivo e atualizar matriz/fechamento/README/estado.

## Tarefas obrigatórias

1. **Manifesto e aprovação sem circularidade.** Separar manifesto imutável M de evento de aprovação A. M inclui hash do artefato de teste, mas não inclui A nem a referência ao próprio hash. Calcular hash de M depois de congelado. A é append-only e externo a M; contém decisão, autor, instante, escopo e hash de M. Qualquer revisão gera M2 e novo A; M1/A1 permanecem preservados.

2. **Prévia diagnóstica versus edit final.** Definir DIAGNOSTIC_PREVIEW, permitido antes de aprovação apenas para julgamento de sincronia, privado/local e marcado como não final/não publicável. Definir FINAL_EDIT_RENDER, bloqueado até SYNC_APPROVED vinculado ao manifesto exato e aos gates independentes aplicáveis. Explicar que o teste obrigatório de Angelo precisa conter áudio e, por isso, sua geração não pode depender de aprovação prévia. Não confundir prévia com liberação de edit ou distribuição.

3. **Fronteira terminal.** Definir limite da última ocorrência com guarda, limite do recorte e censura. Se não houver limite determinável, resultado inconclusivo/bloqueado; nunca inventar fim fonético. Acrescentar casos de teste para recorte com guarda, sem guarda, última palavra censurada e ocorrência única.

4. **Proveniência de valores derivados.** Adicionar origens para transcrição/texto literal, normalização, transformação temporal determinística, derivação de display e adjudicação. Todo derivado aponta para entradas e regra/versão. Não classificar transformação determinística como curadoria humana.

5. **Preflight e inconclusividade.** Definir PREFLIGHT_PASS, PREFLIGHT_BLOCKED e PREFLIGHT_INCONCLUSIVE independentes do gate. Documentar causas e transições; não aprova automaticamente. Pacote inválido não pode ser enviado como aprovável. Pacote completo com incertezas explícitas pode ser enviado a Angelo quando não houver bloqueio duro. Falta de licença/escopo bloqueia processamento e prévia.

6. **Matriz.** Corrigir R6: observação de separação baseline/curadoria nos pilotos não prova imutabilidade/versionamento implementados. Corrigir R12: ausência de sobreposição no piloto Gal é evidência daquele recorte, não teste geral do invariante. Rever outras linhas para separar observação qualitativa, contrato especificado, teste automatizado executado e garantia implementada. Não inflar estados demonstrados.

## Entregáveis

- ADENDO-CORRETIVO-FASE3G-R1-REQ-SIN-06.md
- Nova revisão da matriz de rastreabilidade, preservando a anterior.
- FECHAMENTO-FASE3G-R1-REQ-SIN-06.md
- README e ESTADO-ATUAL-DO-PROJETO.md atualizados.
- Preservar a especificação original 3G e adicionar referências cruzadas.

## Limites

Somente trabalho documental. Não escolher arquitetura/framework, não escrever/alterar/executar código, não implementar gate/render, não abrir/ouvir/copiar/hashear/processar áudio, não criar stem, teste, música, vídeo ou edit, não baixar/instalar nada, não ampliar corpus, não iniciar validação humana, não contatar anotadores, não contratar, não gastar, não alterar E4 humano REV2.

A regra pré-edit continua obrigatória para qualquer futura edit solicitada por Angelo. Esta instrução não autoriza edit alguma.

## Parada

Publicar os documentos, README e estado; refazer leitura remota de tudo; confirmar commits; então parar para revisão independente. Nenhuma fase posterior, arquitetura ou implementação fica autorizada automaticamente. REQ-SIN-06/G1/G2/G3 continuam pendentes.