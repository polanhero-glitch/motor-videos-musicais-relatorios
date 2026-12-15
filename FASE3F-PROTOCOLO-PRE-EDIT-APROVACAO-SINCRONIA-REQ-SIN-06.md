# Fase 3F — Protocolo obrigatório de aprovação de sincronia antes de toda edit (REQ-SIN-06)

Data: 2026-12-15. Escopo exclusivamente documental. Nenhum novo teste, vídeo ou edit foi gerado nesta fase; nada foi baixado, instalado ou gasto.

Base: parecer independente `3f9e31b` e instrução `1eeda5d`; fechamento do método aprovado por Angelo em `5a59bb8` ("Ficou ótimo, está aprovado o método", Gal Costa "Eternamente", após Jorge Ben e Chico Buarque).

## 1. Adendo corretivo C1–C3 (sem sobrescrever documentos históricos)

- **C1 — Cabeçalho da Fase 3E.** O documento `FASE3E-CORRECAO-SCORE-TRAVA-E-VALIDACAO-HUMANA-REQ-SIN-06.md` foi de fato publicado no commit `24200bc`, embora seu cabeçalho diga "RASCUNHO — NÃO PUBLICADO". Correção: a publicação ocorreu. A frase "nada foi executado" e as seções 6/7 que dizem que o piloto não foi executado e nenhum vídeo foi gerado descreviam o rascunho da trilha documental antes do piloto paralelo; o piloto privado em outra voz foi executado, tem relatório sanitizado no mesmo commit `24200bc`, e depois houve correção do "único" e teste final em Gal Costa, julgados por Angelo. Fase 3E documental e piloto são trilhas separadas; a cronologia correta é a dos fechamentos posteriores, não a do cabeçalho do rascunho.
- **C2 — Trava automática ainda não implementada.** A trava fail-closed é desenho normativo/documental, não código implementado nem comprovado automaticamente. No piloto e nos testes seguintes foi usado checklist manual (conferência de letra/repetições, divergência mixagem×stem, invariante `display_end <= next_start`). Nenhum resumo deve afirmar que a trava já bloqueia render em código. Implementação e teste automático da trava são trabalho futuro, fora desta fase.
- **C3 — Score −5 é só sinal de revisão.** Score CTC abaixo de −5 e divergência de início mixagem×stem acima do limiar exploratório (0,30 s) são sinais de revisão: não são veredito de erro, não escolhem a fonte correta e a ausência deles não aprova automaticamente a sincronia. Se bloquearem o fluxo, o bloqueio é operacional, para revisão humana/curadoria registrada — não rejeição da sincronização nem prova de acurácia.

## 2. Regra permanente de Angelo

Antes de toda edit, sem exceção, a Muse envia a Angelo um teste de sincronia com áudio da música/trecho exato que será usado na edit. Angelo aprova ou pede correções de ouvido. A edit só começa depois da aprovação explícita daquele teste por Angelo.

### Estados

| Estado | Significado | Edit |
|---|---|---|
| `SYNC_TEST_PENDING` | Teste não enviado | Proibida |
| `SYNC_TEST_SENT` | Versão identificada enviada a Angelo | Proibida |
| `SYNC_REVISION_REQUESTED` | Angelo pediu melhoria/correção | Proibida; só o teste de sincronia pode ser revisado |
| `SYNC_APPROVED` | Aprovação explícita de Angelo, vinculada a música, gravação/edição, trecho, letra e hash/versão exata do teste | Liberada apenas a edit correspondente |
| `SYNC_REJECTED` / `SYNC_CANCELLED` | Rejeitado ou cancelado | Proibida |

### Regras de validade

- Silêncio nunca é aprovação.
- Feedback ambíguo exige confirmação explícita antes de avançar.
- A aprovação não é transferível entre músicas, gravações, edições, trechos, letras ou versões.
- Qualquer alteração depois da aprovação em letra, tempos, recorte, áudio/edição, parâmetros ou artefato invalida a aprovação e exige novo teste (`SYNC_TEST_PENDING` novamente).
- Registrar quem aprovou, feedback literal, data/hora, identificador/hash do teste e escopo exato aprovado.
- A aprovação do teste de sincronia não concede licença de uso, autorização de publicação/distribuição, nem aprovação do conteúdo visual da edit; esses seguem seus próprios gates.

## 3. Pacote de pré-edit

O pacote enviado a Angelo deve permitir julgar a sincronização antes da edição:

- identificação exata da música, artista, gravação/edição e fonte;
- recorte temporal exato e duração;
- teste de sincronia com áudio, conforme pedido por Angelo;
- letra completa do que é cantado dentro do recorte, repetições como ocorrências distintas e palavras-guarda quando houver canto atravessando a borda;
- tempos de início/fim por palavra, versão do método/modelo e parâmetros relevantes;
- marcação de incerteza, censura nas bordas, divergência mixagem×stem e curadoria manual, separada do resultado automático;
- versão/hash do artefato e espaço para o feedback de Angelo.

Não publicar áudio protegido, stems, vídeos privados ou letras integrais no GitHub; artefatos ficam privados/locais e o GitHub recebe apenas documentação sanitizada. Não enviar áudio a serviços externos.

## 4. Checklist manual de liberação (antes de enviar o teste)

Enquanto a trava automática não estiver implementada (C2), este checklist é manual e deve ser registrado:

1. Confirmar gravação/edição e origem autorizada para o uso privado pretendido.
2. Confirmar letra e repetições por ocorrência, cobrindo tudo o que é cantado dentro do recorte.
3. Confirmar que o recorte cobre todo o canto audível ou termina antes da próxima entrada.
4. Verificar palavras-guarda e censura nas bordas; fim censurado nunca é inventado.
5. Verificar a invariante de exibição `display_end <= next_start` para todas as ocorrências, inclusive a última exibida.
6. Preservar baseline automático e curadoria manual separadamente.
7. Registrar scores e conflitos como sinais de revisão (C3), nunca como verdade.
8. Confirmar que o teste enviado é a versão que será a base da edit; qualquer mudança posterior invalida a aprovação.

Se qualquer item essencial estiver incerto, o estado não avança para `SYNC_TEST_SENT` sem a incerteza ser apresentada claramente a Angelo.

## 5. Limites

Aprovação perceptiva de Angelo em três vozes não é validação científica geral, não mede sílabas foneticamente e não aprova formalmente REQ-SIN-06/G1/G2/G3. E4 humano REV2 inalterado. Esta fase não autoriza novo teste, vídeo, edit, implementação do motor/trava, validação humana, contato com anotadores ou gastos. A regra permanente já vale para a próxima edit solicitada.

Parado para revisão independente.
