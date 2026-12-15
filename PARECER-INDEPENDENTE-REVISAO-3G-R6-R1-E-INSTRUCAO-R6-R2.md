# Parecer independente — revisão da correção 3G-R6-R1 e instrução R6-R2

Data: 15/12/2026. Commit revisado: `2ef4bf684b7be5e1ffc647f4ac9904c6547ca116`.

## Veredito

**A correção R6-R1 resolveu os três achados anteriores e está substancialmente correta.** A matriz passou de 72 para 81 cenários sem renumerar os IDs antigos; o evento A ganhou campos obrigatórios e regra append-only; a última ocorrência usa `terminal_boundary`; e `presentation_acceptance`/`editorial_decision` não podem gerar `SYNC_APPROVED`.

Entretanto, a R6 ainda não está documentalmente fechada. Há duas lacunas no ciclo de vida e na autenticidade do evento A, além de uma precisão de auditoria. Elas devem ser corrigidas em uma rodada documental curta, sem ampliar a fase.

## Achados obrigatórios

### R6-R2-C1 — Correção/revogação de A sem semântica canônica

SCN-A11 exige que correção/revogação seja novo evento A2 com “tipo próprio” e diz que o efeito no gate segue o evento e o escopo. Porém, o vocabulário normativo da §2 enumera apenas `sync_approval`, `presentation_acceptance` e `editorial_decision`. Não define o tipo/ação de correção ou revogação, como A2 referencia/supersede A1, nem a consequência inequívoca de revogar uma aprovação já concedida.

**Correção exigida:**
- Separar semanticamente (a) propósito da decisão — sincronismo, apresentação, editorial — e (b) operação do evento — registro inicial, correção/supersessão, revogação. Não sobrecarregar o campo `purpose` nem inventar um quarto propósito incompatível.
- Definir campos mínimos para relação append-only: identificador único do evento, referência ao evento anterior/supersedido, operação, escopo/hash, decisão literal, autor, instante com fuso e origem verificável.
- Definir a consequência de revogação de `sync_approval` para o gate usando somente o vocabulário canônico já existente. A recomendação de segurança é que a revogação explícita invalide prospectivamente a autorização de render daquele manifesto e reengaje o bloqueio; não pode apagar o fato histórico de que houve aprovação nem reescrever renders passados. Se o estado canônico atual não representar essa transição sem ambiguidade, não inventar estado novo: registrar a lacuna e pedir decisão de Angelo antes de fechar.
- Distinguir correção de metadados do evento de correção de conteúdo do manifesto. Se a correção altera qualquer insumo/resultado do manifesto, criar M2 e exigir preflight e decisão novos; nunca “corrigir A” para manter aprovação de M1 sobre conteúdo alterado.
- Acrescentar cenários sintéticos para revogação antes e depois de `FINAL_EDIT_RENDER`, correção de metadados, correção que na realidade muda M, evento duplicado/fora de ordem e referência a evento inexistente.

### R6-R2-C2 — Campo author não autentica a origem da decisão

A completude atual exige `autor`, mas uma string dizendo “Angelo” não prova que a decisão foi realmente emitida por ele. A regra permanente exige aprovação explícita do usuário para o manifesto exato.

**Correção exigida:**
- Acrescentar proveniência da origem da decisão: canal/origem, referência verificável ao ato de aprovação, instante com fuso, identidade do emissor conforme evidência disponível e vínculo ao hash exato do artefato/manifesto enviado.
- Preservar a decisão/feedback literal e evidência de que a aprovação veio do usuário autorizado, sem inferir autoria apenas de um campo textual.
- Se a origem/autoria não puder ser verificada, o evento não pode gerar `SYNC_APPROVED`; manter o gate pendente/inconclusivo e solicitar confirmação explícita. Não inventar mecanismo de autenticação nem depender de infraestrutura ainda não escolhida.

### R6-R2-C3 — Registro de tentativas de mutação sem alterar o append-only

SCN-A10 diz que a tentativa de editar/apagar A é “rejeitada e registrada”, mas não identifica onde o registro da tentativa fica. É necessário deixar claro que a trilha de A1 não é alterada nem para registrar a tentativa.

**Correção exigida:**
- A tentativa rejeitada pode ser registrada em trilha de auditoria/incidente separada, também append-only, com referência a A1 e sem mutar, excluir ou anexar campos dentro de A1.
- Se não houver trilha de auditoria definida, a regra mínima é rejeitar a mutação e preservar A1; não alegar que a tentativa foi registrada em A1.

## Pontos aprovados a preservar

- Os nove cenários novos da R6-R1 e os 81 IDs/quantidades atuais.
- Campos do evento A, tipo de decisão, hash e escopo exatos.
- Regra de `terminal_boundary` para última ocorrência e separação de teto, fim fonético e `display_end`.
- Separação de `PREFLIGHT_*`, `SYNC_*`, `DIAGNOSTIC_PREVIEW` e `FINAL_EDIT_RENDER`.
- Nenhum cenário executado, nenhuma trava implementada, nenhuma arquitetura escolhida.
- E4 humano REV2 intacto; REQ-SIN-06/G1/G2/G3 pendentes; precisão independente não demonstrada.

## Próxima atividade

Somente correção documental **3G-R6-R2**, conforme a instrução vinculada. Atualizar matriz, oráculos, fechamento, README, estado e Plano-mestre; preservar histórico e IDs existentes; acrescentar cenários novos sem renumerar. Depois, parar para revisão independente.

Não iniciar 3G-R7, arquitetura, código, implementação, teste executado, áudio, vídeo, edit, nova medição, instalação, contratação, contato, compartilhamento ou gasto. A regra pré-edit permanece integralmente ativa.
