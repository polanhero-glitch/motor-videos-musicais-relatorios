# Fechamento da Fase 3G-R6 — conformidade documental (cenários sintéticos e oráculos)

Data: 15/12/2026. Autorização: Angelo, “Ok, sigam”, à proposta 3G-R6 sem contratação. Instrução: [INSTRUCAO-MUSE-FASE3G-R6-CENARIOS-SINTETICOS-CONFORMIDADE.md](INSTRUCAO-MUSE-FASE3G-R6-CENARIOS-SINTETICOS-CONFORMIDADE.md) (commit `4e1dd23`).

## Em simples

A sincronia aprovada por Angelo não muda e nada foi refeito. Esta fase só escreveu, com exemplos inventados, **o que deve acontecer** em cada situação — manifesto, aprovação, mudança que invalida, conferência técnica, palavra cortada pela borda do recorte, margem de incerteza, exceção editorial e liberação do render final — para uma futura implementação ou checklist não ter ambiguidade. Nenhum teste foi executado e nenhuma garantia em código é alegada.

Angelo informou que a Muse fará a medição como já vem fazendo e que os testes enviados estavam muito bons. Isso fica registrado como avaliação positiva do trabalho já realizado — **não** como validação independente, ground truth, aprovação de REQ-SIN-06/G1/G2/G3 ou autorização genérica para novos áudios/trechos/edits. Sem contratação: a cotação da Opção B segue cancelada.

## Entregáveis

- [MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md](MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md) — 101 cenários sintéticos (grupos A–H; 72 originais + 9 da R6-R1 + 8 da R6-R2 + 12 da R6-R3; 89 IDs anteriores preservados), cada um com ID, origem, objetivo, pré-condições, manifesto/entradas mínimas, ação hipotética, resultado/estado esperados, imutabilidade/invalidações, justificativa, classe, risco de falso PASS e critério objetivo.
- [ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md](ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md) — vocabulário canônico, precedência decisória em 10 passos, invariantes I1–I13, mapeamento de preflight e critérios de aceitação/reprovação futura.
- Este fechamento. README, estado atual e Plano-mestre atualizados sobre as versões remotas mais recentes, preservando o histórico.

## Cobertura

| Contrato | Cenários |
|---|---|
| Matriz R1 ocorrência/repetição; R2 cobertura/guardas | B04, C08, D07, H01, H02 |
| Matriz R3 palavra × sílaba | H03 |
| Matriz R4 fronteiras tipadas; R10 refino na janela; R11 continuidade limitada | D08, H04, H05 |
| Matriz R5 conversão rastreável | B08, E12, H07 |
| Matriz R6 baseline/curadoria; R7 proveniência | A05, A06, B05, B09–B11 |
| Matriz R8 score; R9 divergência | C07, C08, H06 |
| Matriz R12 invariante + terminais + censura + exceção + preflight + incerteza | C01–C09, D01–D14, E01–E14, F01–F05, H05, H08 |
| 3G-R4 R10 evidência de censura | D01–D06, D09 |
| 3G-R4 R11 exceção editorial | F01–F05, H08 |
| 3G-R4 R12 estados canônicos × aprovação | C01–C09, G02, G05 |
| Parecer R13.1–R13.7 incerteza (3G-R5) | E01–E14 |
| Matriz R13 manifesto `M` + evento `A` | A01–A31, B01–B12 |
| Matriz R14 gate/preflight/preview × final | C05, C06, C09, G01–G06, H09 |
| Matriz R15 trava em código | G02, G06 — especificada, **não implementada** |
| Matriz R16 interfaces | B11, H03 — só fronteira documental; arquitetura não escolhida |
| Matriz R17 falha segura | C07, D05, E03, H06 |
| Matriz R18 métricas sem tolerância inventada | H10 — nenhuma tolerância criada |
| Matriz R19 sincronia × licença/visual/publicação | A07, G03, H09 |
| Matriz R20 REQ-SIN-06/G1/G2/G3 | G06, H10 — pendentes, não aprovados |

Nenhum contrato R1–R20 da matriz ficou sem cenário ou justificativa; R15/R16/R18/R20 são cobertos como limite honesto (não implementado/não escolhido/sem tolerância/pendente), não como cumprimento.

## Conflitos e ambiguidades encontrados (e como foram tratados)

1. **Colisão de numeração R13**: linha R13 da matriz (manifesto/aprovação) × ressalva R13 do parecer da 3G-R4 (incerteza). Tratamento: matriz sempre citada como “Matriz R13”; incerteza sempre como “R13.1–R13.7 (3G-R5)”. Nenhum documento histórico reescrito.
2. **Abreviações históricas `PASS/INCONCLUSIVE/BLOCKED`**: não executáveis (SCN-C04); só os três identificadores canônicos decidem.
3. **Aprovação de apresentação inconclusiva × liberação final**: aprovação escopada não promove estado (SCN-C06/G05); final como sincronia aprovada exige novo manifesto conforme + aprovação.
4. **Exceção editorial aprovada por Angelo**: vale só como decisão editorial naquele manifesto (SCN-F04); nunca acerto, PASS ou final.
5. **Mutação fora do manifesto**: só não invalida com escopo do hash declarado antes (SCN-B12); ambiguidade ⇒ inconclusivo, não conveniência posterior.
6. **Margem probabilística**: limite rotulado com cobertura, nunca prova determinística (SCN-E02); sem calibração aplicável, desconhecida (SCN-E07).

Nenhum conflito exigiu inventar tolerância, estado novo ou margem padrão. Questões que exigiriam decisão de Angelo: nenhuma para fechar esta fase documental. Decisões futuras (arquitetura, implementação, testes executados, validação formal, qualquer gasto/contratação) continuam exigindo autorização própria — nenhuma é pedida ou presumida aqui.

## Verificações feitas antes de entregar

- Consistência matriz × oráculos × este fechamento (IDs, estados, precedência, invariantes).
- Cenários só com tokens/coordenadas sintéticas; nenhum dado, timestamp ou áudio real; N=4 não reclassificado como cego.
- Positivos, negativos, inconclusivos, mutações, falha segura e regressões sintéticas incluídos.
- Linguagem sem alegar teste executado, trava implementada ou gate aprovado.

## Correção documental 3G-R6-R1 (15/12/2026)

Conforme [parecer independente](PARECER-INDEPENDENTE-REVISAO-FASE3G-R6-E-INSTRUCAO-R6-R1.md) (commit `b6f7fd4`) e [instrução](INSTRUCAO-MUSE-FASE3G-R6-R1-CORRECOES-APPROVACAO-E-FRONTEIRA-TERMINAL.md) (commit `b5b5d19`), Angelo: “Ok, sigam”. Só os três achados foram corrigidos; histórico e IDs antigos preservados, sem renumerar.

1. **R6-C1 — Evento A completo e append-only.** SCN-A01 passa a exigir todos os campos: decisão/feedback literal, autor, instante inequívoco com fuso/timezone, escopo, `manifest_hash` e tipo/propósito. Novos SCN-A09 (campo obrigatório ausente, em todas as variantes), SCN-A10 (editar/apagar A proibido) e SCN-A11 (correção/revogação só por novo evento vinculado; reutilização para outro manifesto segue proibida em SCN-A03). Oráculos §2/§3 item 9 e I1/I2 declaram o esquema mínimo e a imutabilidade append-only.
2. **R6-C2 — Última ocorrência sem `next_start` inventado.** Limite por posição: com sucessora, `next_start`; última, `terminal_boundary` válido conforme 3G-R1 R3. Novos SCN-D11 (guarda válida: `terminal_boundary = display_start` da guarda), SCN-D12 (fim do recorte sem canto posterior, censura honesta, sem copiar teto para `display_end`/`phonetic_end`), SCN-D13 (canto posterior sem guarda ou sem limite defensável: inconclusivo/bloqueado) e SCN-D14 (operador por posição). Oráculos §3 item 6 e I5 formalizam; violação/ausência de limite defensável nunca vira limite implícito.
3. **R6-C3 — Decisão editorial/aceite de apresentação ≠ `SYNC_APPROVED`.** SCN-C06 tipado como `presentation_acceptance` e SCN-F04 como `editorial_decision`; novos SCN-C09 e SCN-F05 tentam promover cada tipo a `SYNC_APPROVED` e exigem rejeição. Só aprovação explícita de sincronismo (`sync_approval`), sobre manifesto exato elegível e com preflight compatível, pode gerar `SYNC_APPROVED`; os outros tipos não alteram preflight nem liberam `FINAL_EDIT_RENDER` (oráculos §2, §3 item 9, I1/I10).

**Número final: 81 cenários** (72 + 9 novos: A09–A11, C09, D11–D14, F05). Matriz, oráculos e este fechamento concordam em IDs, estados e critérios. Nenhum teste foi executado; nada aqui implementa trava/gate nem aprova REQ-SIN-06/G1/G2/G3.

## Correção documental 3G-R6-R2 (15/12/2026)

Conforme [parecer](PARECER-INDEPENDENTE-REVISAO-3G-R6-R1-E-INSTRUCAO-R6-R2.md) (commit `d6d8d47`) e [instrução](INSTRUCAO-MUSE-FASE3G-R6-R2-CICLO-DE-VIDA-E-AUTENTICIDADE-EVENTO-A.md) (commit `2410f5a`), Angelo: “Ok, sigam”. Só o ciclo de vida do evento A foi corrigido; histórico e IDs preservados.

1. **R6-R2-C1:** `purpose` (`sync_approval`/`presentation_acceptance`/`editorial_decision`) separado de `operation` (`record`/`correct`/`revoke`); `event_id` único e `supersedes_event_id` válido/mesmo escopo; correção de metadado sem mudar M × mudança de conteúdo gerando M2/preflight/aprovação novos. Revogar aprovação de sincronismo leva o gate a `SYNC_CANCELLED` prospectivamente, bloqueia render futuro e não apaga aprovação/render passados. Novos A12–A18 cobrem revogação antes/depois do render, metadado, mudança de M, duplicado/fora de ordem, referência inexistente e revogação de evento que não é aprovação de sincronismo.
2. **R6-R2-C2:** `autor=Angelo` sozinho não basta. Exigem-se origem/canal, referência verificável ao ato explícito, identidade do emissor segundo a evidência, instante com fuso, decisão literal e vínculo ao hash exato enviado. Sem verificação, sem `SYNC_APPROVED`; pede-se confirmação. Nenhum mecanismo de autenticação inventado/implementado. Novo A19.
3. **R6-R2-C3:** A10 rejeita mutação e preserva A1 intacto; registro da tentativa, se houver, só em trilha separada de auditoria/incidente append-only, nunca dentro de A1.

**Número final: 89 cenários** (81 + A12–A19). Nenhuma lacuna dependente de Angelo: `SYNC_CANCELLED` já era estado canônico e basta para o bloqueio prospectivo sem inventar estado. Nada foi executado; sem R7/arquitetura/implementação/áudio/vídeo/edit/instalação/gasto/testes executados. REQ-SIN-06/G1/G2/G3 pendentes.

## Correção documental 3G-R6-R3 (15/12/2026)

Conforme [parecer](PARECER-INDEPENDENTE-REVISAO-3G-R6-R2-E-INSTRUCAO-R6-R3.md) (commit `5948193`) e [instrução](INSTRUCAO-MUSE-FASE3G-R6-R3-SEMANTICA-CORRECAO-REAPROVACAO-AUTENTICIDADE-ORDEM.md) (commit `57ee7c8`), Angelo: “Ok, sigam”. Só os quatro problemas residuais do evento A foram fechados documentalmente; os 89 cenários/IDs anteriores foram preservados, sem renumerar nem apagar histórico. A medição continua com a Muse, sem contratação.

1. **R6-R3-A — Correção de metadado reconstruível.** Lista fechada de metadados corrigíveis (transcrição de instante/fuso, `display_label`, `locale_tag`, alias arquivístico sem mudar referência/conteúdo, nota não decisória e normalização só representacional), um campo por evento `correct`, sempre com campo, valor anterior exatamente igual ao vigente, valor corrigido, justificativa, evidência/proveniência recuperável, autor/origem/identidade `VERIFIED`, instante com fuso, escopo, ciclo e hash. A14 foi precisado; A20 rejeita correção de campo crítico (decisão/significado, identidade/autoria, origem, referência, escopo, `purpose`, hash, IDs/operação/ciclo/efeito) e A21 rejeita correção sem antes/depois/justificativa/evidência conferíveis. Caso crítico é fail-closed: antigo intacto, candidato sem efeito, nova decisão só por revogação quando aplicável e novo ato verificável.
2. **R6-R3-B — Reaprovação sem reativar revogado.** Ciclo revogado é terminal em `SYNC_CANCELLED`. Mesmo `M` inalterado e com preflight compatível pode ser reapresentado em novo `approval_cycle_id`; o novo ciclo usa os estados existentes `SYNC_TEST_PENDING`/`SYNC_TEST_SENT` e só vira `SYNC_APPROVED` com novo ato explícito `VERIFIED` citando hash/escopo/ciclo, registrado como novo `record` com `previous_cycle_terminal_event_id` apontando à revogação (A22). Conteúdo/resultado mudado exige novo `M`, preflight, teste e ciclo (A23). Replay, cópia com novo ID, reordenação ou referência à aprovação antiga nunca reativa o ciclo revogado (A24). Nenhum estado de gate novo foi criado; `approval_cycle_id` é identificador documental de ciclo, sem alegação de implementação.
3. **R6-R3-C — Autenticidade com critério observável.** Rótulos documentais `VERIFIED`/`UNVERIFIABLE`/`CONFLICTING`, explicitamente fora do vocabulário de gate. `VERIFIED` exige referência recuperável ao ato exato, conteúdo preservado com decisão e contexto/hash/escopo/ciclo apresentados, origem/canal e proveniência íntegros, evidência recuperável ligando o emissor a Angelo além de nome/`autor`/declaração, instante com fuso coerente e cópia conferindo sem divergência material (A25). Falta/insuficiência é `UNVERIFIABLE`, sem efeito e com pedido de confirmação por canal preservável (A19/A26); contradição material é `CONFLICTING`, sem efeito, sem desempate por conveniência e com final bloqueado até novo ato verificável (A27). Nenhuma autenticação técnica foi inventada ou alegada implementada.
4. **R6-R3-D — Ordem determinística pela cadeia.** Precedência vem das referências válidas dentro do ciclo e entre ciclos, após autenticidade/escopo/manifesto/ciclo; chegada e timestamp isolado não decidem (A16/A31). Mesmo ID + mesmo conteúdo canônico é replay idempotente; mesmo ID + conteúdo divergente é colisão rejeitada, sem vencedor por chegada/relógio (A28). IDs diferentes para o mesmo ato são duplicidade semântica sem segundo efeito, ou `CONFLICTING` se divergirem (A29). Cadeia válida recebida fora de ordem fica retida sem efeito parcial e, reconstruída íntegra e única, é aplicada na ordem da cadeia; predecessor ausente é inconclusivo (A30). Bifurcação, referência obsoleta ou timestamp contraditório sem correção evidenciada congela o efeito no último ancestral inequívoco e bloqueia final até novo ato verificável (A31).

**Número final: 101 cenários** (89 + A20–A31). Matriz, oráculos e este fechamento concordam em IDs, estados, rótulos documentais e critérios. Nada foi executado; sem R7/arquitetura/implementação/código/testes executados/novas medições/áudio/vídeo/edit/instalação/contato/contratação/gasto. REQ-SIN-06/G1/G2/G3 pendentes; precisão independente não demonstrada.

## Limites e parada

Sem contratação, cotação, contato, gasto, áudio novo, vídeo, edit, download/instalação, código, arquitetura, implementação ou testes automatizados. E4 humano REV2 inalterado. Precisão independente não demonstrada. REQ-SIN-06/G1/G2/G3 pendentes. Regra permanente pré-edit ativa: antes de toda edit, teste de sincronia com gravação/trecho/letra exatos e aprovação explícita de Angelo daquele manifesto. **Parado para revisão independente e decisão de Angelo; 3G-R7 não iniciada.**
