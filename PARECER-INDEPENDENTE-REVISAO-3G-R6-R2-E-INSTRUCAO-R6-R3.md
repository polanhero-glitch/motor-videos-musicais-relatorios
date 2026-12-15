# Parecer independente — revisão 3G-R6-R2 e instrução corretiva R6-R3

Data: 15/12/2026. Commit revisado: Muse `edbcf7027bcfb9b341e837c6af681b256d24f15f`. Escopo: revisão documental da matriz (89 cenários), oráculos e fechamento. Nenhum áudio, vídeo, código ou teste foi executado.

## Veredito

**R6-R2 está substancialmente correta, mas ainda não fecha documentalmente o ciclo de vida de A.** Os três achados R6-R2 foram tratados de forma coerente: propósito separado de operação; revogação prospectiva para `SYNC_CANCELLED`; autenticidade exige mais que o texto `autor`; tentativa de mutação não altera A1 e eventual auditoria fica fora do evento imutável. A matriz preserva os 81 cenários anteriores e acrescenta A12–A19, totalizando 89. A distinção entre cenário sintético, oráculo, teste executado e garantia implementada continua honesta.

Não aprovo ainda o fechamento da R6 porque há quatro ambiguidades residuais:

## R6-R3-A — correção de metadado precisa preservar o antes/depois

SCN-A14 permite corrigir metadado de A (ex.: fuso transcrito) por novo evento `correct`, mas não exige registrar o valor original, o valor corrigido, o campo exato, a justificativa e a evidência que sustenta a correção. Sem isso, a cadeia A1→A2 pode continuar append-only, mas não permite reconstruir precisamente o que foi corrigido. Definir também quais campos são metadados corrigíveis. Não permitir que `correct` altere semanticamente decisão literal, identidade/autoria, origem, referência ao ato, escopo, `purpose` ou `manifest_hash`; mudança nesses elementos deve seguir revogação/rejeição e novo ato verificável, sem reescrever A1.

## R6-R3-B — reaprovação depois de revogação não tem ciclo inequívoco

A12 diz que `SYNC_CANCELLED` bloqueia render até novo ciclo de teste/aprovação, mas o contrato não define como esse novo ciclo é representado: novo evento `record` ou `correct`? Novo evento raiz ou ligado à cadeia revogada? Como distinguir duas aprovações legítimas do mesmo manifesto, mantendo idempotência e evitando replay? Definir transição e identidade de ciclo sem inventar estado de gate. A revogação deve permanecer eficaz para o ciclo revogado; nenhuma aprovação antiga pode ser reativada por replay, duplicação ou reordenação. Se a mesma M puder ser reavaliada, o novo ciclo precisa de identificador/rastreabilidade inequívocos; se não puder, explicitar por que um novo M é necessário.

## R6-R3-C — “origem/autoria verificáveis” ainda é critério subjetivo

§3 item 9 e I1 exigem origem/canal, referência verificável ao ato e identidade do emissor segundo evidência disponível, mas não definem o mínimo observável para declarar essa verificação satisfeita ou inconclusiva. Especificar critérios documentais de aceitação/rejeição: a referência deve apontar ao ato exato, ser recuperável, preservar o conteúdo/escopo/hash apresentado e permitir conferir a identidade segundo evidência disponível; mera descrição textual, nome de usuário ou afirmação da própria pessoa não bastam. Não prescrever nem alegar autenticação técnica inexistente. Na ausência de evidência verificável, o resultado é não aprovado e exige confirmação explícita por canal cuja evidência possa ser preservada.

## R6-R3-D — ordenação, duplicidade e colisão de event_id

A16 cobre duplicado idêntico e eventos fora de ordem/conflitantes, mas não define a fonte autoritativa de ordenação nem separa claramente: (a) mesmo `event_id` e mesmo conteúdo (replay idempotente); (b) mesmo `event_id` com conteúdo diferente (colisão/adulteração, rejeitar e sinalizar); (c) IDs distintos com mesmo ato/referência (possível duplicação semântica); (d) eventos recebidos fora de ordem, mas encadeados por `supersedes_event_id`. Definir precedência determinística baseada em cadeia verificável, sem usar timestamp isolado como ordem autoritativa. Nenhum evento conflitante pode alterar o efeito vigente.

## Instrução única à Muse

Executar somente a correção documental **3G-R6-R3**, conforme `INSTRUCAO-MUSE-FASE3G-R6-R3-SEMANTICA-CORRECAO-REAPROVACAO-AUTENTICIDADE-ORDEM.md`:

1. Preservar os 89 IDs e todo o histórico; acrescentar cenários para A12–A19 sem renumerar, e atualizar matriz, oráculos, fechamento, README, estado atual e Plano-mestre.
2. Fechar R6-R3-A–D com regras e critérios objetivos, cobrindo também correção de campo crítico, reaprovação do mesmo manifesto, replays, colisões e entrega fora de ordem.
3. Não inventar estados de gate, mecanismos de autenticação, arquitetura ou comportamento não suportado. Se a reaprovação exigir uma decisão de produto que não possa ser resolvida pelo contrato existente, registrar a pergunta e parar para Angelo.
4. Manter a separação entre evento imutável A e trilha de incidente externa; nunca completar ou editar A1 retroativamente.
5. Ao final, conferir concordância matriz × oráculos × fechamento × README × estado × Plano-mestre e parar para nova revisão independente.

## Limites

Somente documentação e exemplos sintéticos. Sem áudio, vídeo, preview, edit, medição nova, código, arquitetura, implementação, testes executados, instalação/download, contato, contratação, compartilhamento ou gasto. A cotação Opção B continua cancelada. E4 humano REV2 permanece intacto. REQ-SIN-06/G1/G2/G3 continuam pendentes; precisão independente não demonstrada; N=4 conhecido/contaminado não é conjunto cego. A regra pré-edit permanece: antes de cada edit, teste de sincronismo com a gravação/edição/trecho/letra exatos e aprovação explícita de Angelo para aquele manifesto. **Não iniciar 3G-R7.**
