# Instrução à Muse — Fase 3F: protocolo obrigatório de aprovação de sincronia antes de toda edit

Base: parecer independente do fechamento 5a59bb8.  
Autorização: exclusivamente documental nesta fase. Não produzir novo teste, vídeo ou edit.

## 1. Corrigir as inconsistências (C1–C3)

Publicar adendo corretivo sem sobrescrever documentos históricos:
- O documento Fase 3E foi de fato publicado no commit 24200bc, embora seu cabeçalho diga “RASCUNHO — NÃO PUBLICADO”. Corrigir por adendo: publicação ocorreu; a frase “nada foi executado” deve ser delimitada à trilha documental Fase 3E, não ao piloto paralelo.
- Seções 6/7 da Fase 3E dizem que o piloto não foi executado e nenhum vídeo foi gerado. Isso descrevia o rascunho antes do piloto; o piloto foi executado e tem relatório sanitizado no mesmo commit. Registrar a cronologia correta e separar Fase 3E documental do piloto.
- A trava fail-closed é desenho normativo/documental; não está implementada nem comprovada automaticamente. O piloto usou checklist manual. Atualizar resumos para não afirmar que a trava já bloqueia render em código.
- Score CTC abaixo de −5 e divergência mixagem×stem são sinais de revisão. Não são veredito de erro, não escolhem a fonte correta e não aprovam automaticamente quando ausentes. Se bloquearem o fluxo, o bloqueio é operacional para revisão, não rejeição da sincronização.

## 2. Formalizar a regra permanente de Angelo

Antes de toda edit, sem exceção, enviar a Angelo um teste de sincronia com áudio da música/trecho exato que será usado. A edit só começa após aprovação explícita daquele teste por Angelo.

Definir os estados:
- SYNC_TEST_PENDING: não enviado; edição proibida.
- SYNC_TEST_SENT: versão identificada enviada; edição proibida.
- SYNC_REVISION_REQUESTED: Angelo solicitou melhoria; somente o teste de sincronia pode ser revisado.
- SYNC_APPROVED: aprovação explícita vinculada à música, gravação/edição, trecho, letra e hash/versão exata do teste; libera apenas a edit correspondente.
- SYNC_REJECTED / SYNC_CANCELLED: edição proibida.

Regras:
- Silêncio nunca é aprovação.
- Feedback ambíguo exige confirmação.
- A aprovação não é transferível entre músicas, gravações, edições, trechos, letras ou versões.
- Qualquer mudança em áudio/edição, recorte, letra, tempos, parâmetros ou artefato depois da aprovação invalida a aprovação e exige novo teste.
- Registrar quem aprovou, feedback literal, data/hora, identificador/hash do teste e escopo exato.
- A aprovação do teste de sincronia não concede licença de uso, autorização de publicação/distribuição, nem aprovação do conteúdo visual da edit.

## 3. Especificar o pacote de pré-edit

O pacote deve ser suficiente para Angelo julgar a sincronização antes da edição:
- identificação exata da música, artista, gravação/edição e fonte;
- recorte temporal exato e duração;
- teste de sincronia com áudio conforme solicitado por Angelo;
- letra completa do que é cantado dentro do recorte, repetições como ocorrências distintas e palavras-guarda se houver canto atravessando a borda;
- tempos de início/fim por palavra, versão do método/modelo e parâmetros relevantes;
- marcação de incerteza, censura, divergência mixagem×stem e curadoria manual;
- versão/hash do artefato e feedback de Angelo.

Não publicar áudio protegido, stems, vídeos privados ou letras integrais no GitHub. Manter artefatos privados/localmente e publicar apenas documentação sanitizada quando necessário. Não enviar áudio a serviços externos.

## 4. Checklist de liberação

Antes de enviar o teste:
1. confirmar a gravação/edição e a origem autorizada para o uso privado pretendido;
2. confirmar letra e repetições por ocorrência;
3. confirmar que o recorte cobre todo o canto audível, ou termina antes da próxima entrada;
4. verificar palavras-guarda e censura nas bordas;
5. verificar a invariante de exibição display_end <= next_start, inclusive última ocorrência;
6. preservar baseline automático e curadoria manual separadamente;
7. registrar scores e conflitos como sinais de revisão, nunca como verdade;
8. confirmar que o teste enviado é a versão que será usada como base da edit.

Se qualquer item essencial estiver incerto, o estado não pode avançar para SYNC_TEST_SENT sem a incerteza ser apresentada claramente a Angelo.

## 5. Escopo e proibições desta Fase 3F

- Apenas documentação, adendo, protocolo, README e estado.
- Não iniciar novo teste acústico, abrir/processar outra gravação, gerar vídeo ou realizar edit.
- Não implementar trava automática, arquitetura definitiva ou motor.
- Não iniciar validação humana, contatar anotadores, pedir cotações, contratar ou gastar.
- Não alterar E4 humano REV2.
- Não declarar REQ-SIN-06/G1/G2/G3 formalmente aprovados.

## 6. Entrega e parada

Publicar:
1. adendo corretivo C1–C3;
2. protocolo Fase 3F de pré-edit e estados de aprovação;
3. README atualizado;
4. ESTADO-ATUAL atualizado.

Verificar os quatro arquivos após publicação e confirmar os commits. Depois parar para revisão independente e Angelo. A regra permanente já vale para a próxima edit solicitada, mas esta fase não autoriza produzir um novo teste ou uma edit por conta própria.
