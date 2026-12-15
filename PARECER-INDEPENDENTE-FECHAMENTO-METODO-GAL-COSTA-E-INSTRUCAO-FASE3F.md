# Parecer independente — fechamento de aprovação do método e próximo passo operacional (REQ-SIN-06)

**Commit revisado:** 5a59bb89f98bbfe81b376d38bd3db69dd890cdcd  
**Base adicional revisada:** commit 24200bc0441117a0d7b38e6202e9e1948f8216e1, relatório do piloto privado e documento Fase 3E.

## Veredito

**Aprovação perceptiva do método por Angelo: reconhecida e registrada. Fechamento: aprovado com correções documentais obrigatórias.** O resultado em três vozes distintas (Jorge Ben, Chico Buarque e Gal Costa) é evidência qualitativa relevante de utilidade prática. A regra permanente de Angelo — teste de sincronia com áudio antes de toda edit e nenhuma edit antes de aprovação explícita — passa a ser requisito operacional obrigatório do fluxo de produção.

Isso não equivale a validação científica geral, aprovação formal de REQ-SIN-06/G1, nem liberação da arquitetura/implementação definitiva. G2/G3 permanecem pendentes. O método atual é uma receita assistida para sincronização de palavras, não validação fonética de sílabas.

## 1. Evidências reconhecidas

- Jorge Ben: primeiro trecho recebeu avaliação “MUITO bom”; segundo trecho exigiu correção da letra expandida por repetição omitida e depois foi aprovado como “muito bom”.
- Chico Buarque: o piloto revelou deriva nas quatro últimas ocorrências porque a letra/recorte não cobria adequadamente todo o canto presente; a curadoria manual adotou a proposta do stem e Angelo aprovou o resultado após corrigir a palavra “único”/a borda de exibição.
- Gal Costa: Angelo declarou “Ficou ótimo, está aprovado o método”; relatório registra zero flags de checklist mixagem×stem, zero sobreposições de exibição e nenhuma correção manual dos tempos.

O conjunto demonstra utilidade perceptiva em três vozes, mas é pequeno, não cego e sem referência humana temporal independente. “Zero flags” não é prova de ausência de erro; concordância mixagem×stem não é ground truth.

## 2. Correções documentais obrigatórias identificadas

### C1 — Fase 3E publicada com rótulo e conteúdo de rascunho

No commit 24200bc, o arquivo FASE3E-CORRECAO-SCORE-TRAVA-E-VALIDACAO-HUMANA-REQ-SIN-06.md foi adicionado ao GitHub, mas começa com “RASCUNHO — NÃO PUBLICADO” e afirma que nada foi publicado. Isso contradiz a existência do próprio commit e o README/estado que o apresenta como fase concluída. Além disso, as seções 6 e 7 afirmam que o piloto não foi executado e que nenhum vídeo foi gerado, enquanto o mesmo commit contém o relatório do piloto privado já executado. É necessário publicar adendo corretivo, sem apagar histórico, esclarecendo que o documento foi publicado no commit, que seu conteúdo é a conclusão documental, e que as frases “nada foi executado” referem-se exclusivamente à trilha documental Fase 3E — não ao piloto paralelo. Distinguir inequivocamente as duas trilhas.

### C2 — “Trava fail-closed” não foi implementada

O próprio relatório do piloto diz corretamente que a trava automática formal não estava implementada/comprovada e que foi usado checklist de revisão explícita. O resumo do estado/README chama a Fase 3E de “trava fail-closed” sem deixar igualmente visível que é especificação normativa, não código operacional. Corrigir o status em README/estado e em qualquer resumo: desenho documental fail-closed concluído; implementação e teste automatizado não realizados.

### C3 — Score −5 não é veredito de sincronização

A Fase 3E rebaixa o score CTC a compatibilidade condicionada e alerta de triagem. O fechamento 5a59bb8, no resumo operacional, volta a escrever “score médio < −5 nas duas fontes ⇒ inconclusivo”. Isso só pode permanecer como bloqueio operacional de revisão, nunca como evidência de que o tempo está errado ou como gate de qualidade. Registrar explicitamente que score baixo exige inspeção/curadoria; não decide qual fonte está correta e não libera automaticamente quando alto. A divergência entre fontes também é sinal de revisão, não prova de que uma delas está certa.

### C4 — Regra de produção deve virar gate com estados auditáveis

A regra de Angelo está clara, mas precisa de um procedimento inequívoco:
- SYNC_TEST_PENDING: teste ainda não enviado/aprovado; edição proibida.
- SYNC_TEST_SENT: versão identificada entregue a Angelo; edição proibida.
- SYNC_REVISION_REQUESTED: Angelo pediu correção; revisar somente o teste de sincronia.
- SYNC_APPROVED: aprovação explícita de Angelo para aquela música, gravação/edição, trecho, letra e versão/hash do teste; somente então a edit correspondente pode começar.
- SYNC_REJECTED ou SYNC_CANCELLED: edição proibida.

A aprovação não é transferível entre músicas, gravações, edições, recortes, letras ou versões. Qualquer alteração após aprovação invalida a aprovação e exige novo teste. “Ficou bom” só conta se for inequivocamente resposta ao teste identificado; na dúvida, pedir confirmação. Registrar feedback literal, data, versão e decisão. Nunca interpretar silêncio como aprovação.

## 3. Próximo passo autorizado — Fase 3F documental

A próxima etapa deve transformar a regra permanente em protocolo operacional de pré-edit e reconciliar C1–C3. Produzir:
1. adendo corretivo C1–C3 à Fase 3E e ao fechamento 5a59bb8, preservando históricos;
2. protocolo Fase 3F de pré-edit com estados, artefatos, aprovação específica, invalidação por mudança e trilha de auditoria;
3. checklist de qualidade do teste de sincronia: letra integral do trecho, repetições por ocorrência, palavras-guarda, entradas/saídas, limites do recorte, ausência de sobreposição visual e preservação de incertezas/conflitos;
4. distinção entre teste de sincronia aprovado e autorização para editar/publicar/distribuir a música ou o vídeo;
5. atualizações de README e estado.

**Escopo desta autorização:** exclusivamente documental. Não iniciar uma nova faixa, teste acústico, vídeo, edit, implementação, arquitetura definitiva, validação humana, contratação ou gastos nesta Fase 3F. A regra de pré-aprovação vale para toda edit futura solicitada por Angelo; cada teste deverá estar vinculado à música/edição/trecho concreto daquela edit e respeitar autorizações aplicáveis. O teste pré-edit não é a edit.

## 4. Critério de encerramento e limites

Fase 3F termina com protocolo documental publicado, referências verificadas e estado explícito. Depois, parar para revisão independente e Angelo. Não avançar automaticamente para implementação.

REQ-SIN-06/G1 não estão formalmente aprovados por validação independente; G2/G3 pendentes. O método aprovado por Angelo é o fluxo assistido atual, em nível perceptivo e para sincronização de palavras. Fronteiras fonéticas de sílabas, erro temporal contra referência independente, generalização e automação fail-closed continuam sem validação.
