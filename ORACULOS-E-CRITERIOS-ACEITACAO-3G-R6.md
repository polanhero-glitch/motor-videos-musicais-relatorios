# Oráculos e critérios de aceitação — Fase 3G-R6

Data: 15/12/2026. Documento normativo-documental que acompanha a [matriz de cenários](MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md). Define como decidir cada cenário sem ambiguidade, para uma futura implementação ou checklist manual. **Nada aqui foi executado**: são oráculos especificados, não testes automatizados nem garantia implementada.

## 1. Quatro coisas que nunca se confundem

| Nível | O que é | Existe na R6? |
|---|---|---|
| Exemplo ilustrativo | Cenário sintético com tokens/coordenadas artificiais | Sim |
| Oráculo especificado | Resultado/estado esperado e critério objetivo para julgar conformidade futura | Sim |
| Teste automatizado executado | Código rodado contra os cenários, com resultado registrado | **Não** |
| Garantia implementada | Bloqueio real em código provado por teste | **Não** |

É proibido escrever que um contrato “passou em teste” com base nesta fase.

## 2. Vocabulário canônico (único executável no futuro)

- Preflight: somente `PREFLIGHT_PASS`, `PREFLIGHT_INCONCLUSIVE`, `PREFLIGHT_BLOCKED`. Abreviações (`PASS` etc.) em prosa/histórico não são estados.
- Gate: `SYNC_TEST_PENDING`, `SYNC_TEST_SENT`, `SYNC_REVISION_REQUESTED`, `SYNC_APPROVED`, `SYNC_REJECTED`, `SYNC_CANCELLED`.
- Fim fonético: `observed`, `right_censored`, `unknown` — mutuamente exclusivos. `phonetic_end` observado ou `null`; `phonetic_end_lower_bound` só em `right_censored` válido.
- Grandezas terminais independentes: `terminal_boundary` (teto), fim fonético/limite inferior (evidência) e `display_end` (apresentação derivada/curada). Nenhuma copia a outra automaticamente.
- Artefatos: `DIAGNOSTIC_PREVIEW` (privado, sinalizado, não-final) ≠ `FINAL_EDIT_RENDER`.
- Propósito da decisão no evento `A` (`purpose`): `sync_approval`, `presentation_acceptance` ou `editorial_decision`. Só `sync_approval` pode gerar `SYNC_APPROVED`, nas condições da §3 item 9.
- Operação do evento (`operation`, campo distinto de `purpose`): `record` (registro inicial de um ciclo), `correct` (correção de metadado) ou `revoke` (revogação). Correção/revogação mantém o `purpose` do alvo, tem `event_id` próprio e `supersedes_event_id` apontando à cabeça anterior do mesmo escopo/manifesto/ciclo. Não existe quarto propósito para correção/revogação.
- Ciclo de aprovação (`approval_cycle_id`): identificador documental do ciclo de teste/aprovação de um manifesto. Eventos novos de `sync_approval` devem carregá-lo; em cadeia legada sem o campo, o ciclo é identificado pelo `event_id` do `record` raiz. Novo ciclo após revogação usa novo `record`, `supersedes_event_id=null` e `previous_cycle_terminal_event_id` apontando ao evento de revogação do ciclo anterior. Isto é contrato documental, não implementação alegada.
- Avaliação documental de autenticidade: `VERIFIED`, `UNVERIFIABLE` ou `CONFLICTING`. São rótulos de avaliação da evidência, **não** estados de gate, não mecanismo de autenticação e não prova criptográfica.

## 3. Precedência decisória (ordem obrigatória)

Quando várias regras incidem, decide-se nesta ordem; falha anterior não é compensada por sucesso posterior:

1. **Identidade/integridade**: manifesto `M`, `manifest_hash`, proveniência completa. Hash divergente ou valor órfão ⇒ sem aprovação; pacote apresentado como completo ⇒ `PREFLIGHT_BLOCKED`.
2. **Cobertura da letra**: toda repetição é ocorrência distinta; letra cobre todo canto do recorte, com guardas. Falha ⇒ `PREFLIGHT_BLOCKED`, qualquer que seja score/concordância/margem.
3. **Evidência e atribuição**: suporte efetivo, semântica de intervalo, conflito, atribuição defensável. Sem isso, fim é `unknown` (nunca promovido por legenda, teto ou margem).
4. **Incerteza**: registro completo e válido (R13.2–R13.6). Desconhecida/inválida ⇒ `value: null`, `unknown`, limite nulo; apresentada como censura provada ⇒ `PREFLIGHT_BLOCKED`.
5. **Derivação do limite**: fórmula e guardas R13.7 na ordem; margem nunca cria cobertura.
6. **Invariantes de exibição** (R6-C2): limite por posição — ocorrência com sucessora exibida usa `next_start` (`display_end <= next_start`); **última ocorrência usa `terminal_boundary` válido** conforme 3G-R1 R3 (`display_end <= terminal_boundary`), sem inventar `next_start` implícito. Casos R3: (1) guarda válida ⇒ `terminal_boundary = display_start` da guarda; (2) nada cantado após a última dentro do recorte ⇒ `terminal_boundary` = fim do recorte, com censura honesta e sem fim fonético inventado; (3) canto posterior sem guarda ou sem limite defensável ⇒ inconclusivo/bloqueado, nunca limite implícito. `terminal_boundary` não vira `phonetic_end` nem é copiado automaticamente para `display_end`. Violação/ausência de limite defensável ⇒ `PREFLIGHT_BLOCKED` ou inconclusivo conforme o contrato, nunca aprovação.
7. **Exceção editorial**: `display_end < phonetic_end_lower_bound` ⇒ `PREFLIGHT_BLOCKED` para pacote aprovável, sempre.
8. **Preflight**: mapear o caso ao estado canônico (tabela §5). `PREFLIGHT_PASS` é só verificação técnica.
9. **Evento de decisão `A`** (R6-C1/R6-C3; R6-R2-C1/C2/C3; R6-R3-A–D): externo a `M`, append-only, não editável nem excluível. Esquema mínimo: `event_id` único, `purpose`, `operation` (`record`/`correct`/`revoke`), `approval_cycle_id` quando `purpose=sync_approval`, `supersedes_event_id` (nulo só em `record`; obrigatório, existente, mesma cabeça/escopo/manifesto/ciclo em `correct`/`revoke`), `previous_cycle_terminal_event_id` obrigatório em novo ciclo após revogação e nulo nos demais casos, decisão/feedback literal, autor, origem/canal, referência recuperável ao ato explícito, evidência de identidade do emissor, instante de ocorrência com fuso/timezone, instante de recebimento quando distinto, escopo e `manifest_hash = hash(M)` vinculado ao artefato/manifesto e ao ciclo apresentados. `autor` textual sozinho não autentica. Silêncio/ambiguidade não aprovam; `presentation_acceptance`/`editorial_decision` nunca geram `SYNC_APPROVED` nem liberam final. Tentativa de mutação é rejeitada sem alterar o evento alvo; registro, se houver, só em trilha separada de auditoria/incidente append-only.
   - **Correção de metadado (R6-R3-A).** Só são corrigíveis, um campo por evento `correct`: transcrição do instante/fuso de ocorrência; `display_label`; `locale_tag`; alias de localização arquivística que não muda a referência nem o conteúdo do ato; nota descritiva não decisória; e normalização apenas representacional cujo valor canônico permanece idêntico. O evento deve registrar `corrected_field`, `previous_value` exatamente igual ao valor vigente na cabeça referenciada, `corrected_value`, justificativa, evidência/proveniência recuperável que prove a correção, autor/origem/identidade avaliados `VERIFIED`, instante com fuso, escopo, ciclo e `manifest_hash`. Falta/divergência de qualquer item ⇒ sem efeito. É proibido usar `correct` para mudar decisão literal ou seu significado, identidade/autoria, origem/canal, referência ao ato, escopo, `purpose`, `manifest_hash`, `event_id`, `operation`, `supersedes_event_id`, `approval_cycle_id` ou efeito de gate. Caso crítico é fail-closed: evento antigo intacto, candidato sem efeito; nova decisão só por revogação quando aplicável e novo ato verificável em novo ciclo. Se a evidência mostra que o evento vigente nunca foi verificável ou está em conflito, ele não sustenta liberação futura; o estado é recalculado sem ele, preservando histórico/render passado. Correção válida de metadado não muda `M`, preflight nem efeito; qualquer mudança de conteúdo/resultado gera novo `M`, preflight e aprovação.
   - **Revogação e reaprovação (R6-R3-B).** Revogar `sync_approval` válido leva o gate daquele `(M, ciclo)` a `SYNC_CANCELLED` prospectivamente, bloqueia novo `FINAL_EDIT_RENDER` e não apaga aprovação/render históricos. O ciclo revogado é terminal e nunca é reativado por replay, duplicação, reordenação ou referência ao evento antigo. Se `M` não mudou e o preflight continua compatível, pode abrir-se novo ciclo do mesmo `M`: reapresenta-se o teste exato identificado pelo novo `approval_cycle_id`; o gate do novo ciclo é `SYNC_TEST_PENDING` antes do envio e `SYNC_TEST_SENT` após o envio; só novo ato explícito `VERIFIED` citando hash, escopo e ciclo, registrado como novo `record` com `previous_cycle_terminal_event_id` igual à revogação, gera `SYNC_APPROVED` para o novo ciclo. Só um ciclo aberto por manifesto de cada vez; abertura paralela ou aprovação sem ciclo inequívoco é inconclusiva e não promove gate. Se conteúdo/resultado mudou, é novo `M`/hash, novo preflight, novo teste e novo ciclo; aprovação/revogação antigas são só histórico do `M` anterior.
   - **Autenticidade documental (R6-R3-C).** `VERIFIED` exige, ao mesmo tempo: (a) referência recuperável ao ato exato, não só a uma conversa genérica; (b) conteúdo preservado que mostre decisão literal inequívoca e o contexto apresentado, incluindo manifesto/hash, escopo e ciclo quando aplicável; (c) origem/canal identificável e proveniência íntegra da referência até o registro do evento, incluindo transcrições/transformações; (d) evidência recuperável que ligue o emissor do ato a Angelo, além de nome de exibição, nome de usuário, campo `autor` ou declaração textual; (e) instante com fuso coerente com a cadeia; (f) cópia/registro preservado conferindo com a referência, sem divergência material. Nome de usuário, `autor`, texto declarativo ou referência não recuperável, isoladamente, nunca bastam. Falta/insuficiência sem contradição direta ⇒ `UNVERIFIABLE`: nenhum efeito de gate, sem `SYNC_APPROVED`, e pede-se confirmação explícita por canal cuja evidência possa ser preservada; revogação alegada `UNVERIFIABLE` não cancela, mas bloqueia `FINAL_EDIT_RENDER` até esclarecimento. Contradição material de identidade, decisão, origem, instante, escopo, ciclo, hash ou versões do ato ⇒ `CONFLICTING`: candidato sem efeito, final bloqueado e nenhum desempate por conveniência; resolução só por novo ato explícito verificável. Nenhum mecanismo de autenticação é inventado, instalado ou alegado implementado; `VERIFIED` significa apenas que os critérios documentais observáveis foram satisfeitos.
   - **Ordenação, duplicidade e colisão (R6-R3-D).** A precedência determinística vem da cadeia de referências válidas (`supersedes_event_id` dentro do ciclo e `previous_cycle_terminal_event_id` entre ciclos), depois de autenticidade, escopo, manifesto e ciclo conferidos. Timestamp de ocorrência é metadado de consistência e instante de recebimento é metadado de entrega; nenhum dos dois, isolado ou por ordem de chegada, é autoridade de ordenação nem desempata conflito. Mesmo `event_id` e mesmo conteúdo canônico = replay idempotente, sem segundo efeito. Mesmo `event_id` e conteúdo divergente = colisão rejeitada/sinalizada; se nenhum dos divergentes foi aplicado, nenhum produz efeito até resolução por referência autoritativa verificável. IDs diferentes para o mesmo ato/referência, propósito, manifesto, escopo, ciclo e decisão semântica = duplicidade semântica sem segundo efeito; mesmo ato com decisão/hash/escopo divergente = `CONFLICTING`, sem efeito novo. Cadeia válida recebida fora de ordem fica retida sem efeito parcial até reconstrução íntegra e única, e então é aplicada na ordem da cadeia; predecessor ausente ⇒ inconclusivo e cabeça anterior inalterada. `correct`/`revoke` devem referenciar a cabeça vigente do ciclo; referência a ancestral já superado, bifurcação de sucessores incompatíveis ou timestamp que contradiz a cadeia sem correção evidenciada congela o efeito no último ancestral inequívoco, bloqueia final e exige novo ato explícito verificável para resolver. Nenhum evento conflitante, incompleto, obsoleto ou de ciclo terminal altera o efeito vigente.
10. **Liberação**: `FINAL_EDIT_RENDER` só com `SYNC_APPROVED` do manifesto exato **e** gates independentes (direitos, visual, publicação) satisfeitos. Aprovação de sincronia não concede nenhum deles.

## 4. Invariantes (oráculos)

- **I1 Identidade, completude e autenticidade de A**: `SYNC_APPROVED` para `(M, ciclo)` só existe com evento `A` completo, `purpose=sync_approval`, operação/cadeia válidas, decisão literal explícita, escopo e `manifest_hash == hash(M)`, ciclo inequívoco, manifesto exato elegível, preflight compatível e avaliação documental `VERIFIED` por todos os critérios da §3 item 9. Campo ausente, `UNVERIFIABLE`, `CONFLICTING`, hash/escopo/ciclo divergente ou outro `purpose` ⇒ sem `SYNC_APPROVED`. `VERIFIED` não é estado de gate nem autenticação técnica implementada.
- **I2 Imutabilidade append-only, ciclo de vida e ordem**: `M`, baseline, evidência e eventos `A` nunca são editados nem excluídos. `purpose` ≠ `operation`. Correção válida é só de metadado corrigível, um campo por evento, com campo, valor anterior vigente, valor corrigido, justificativa e evidência recuperável; campo crítico nunca muda por `correct`. Mudança de conteúdo/resultado = novo `M` + preflight + novo ciclo/aprovação. Revogação torna o ciclo terminal em `SYNC_CANCELLED`, prospectivamente e sem apagar histórico; reaprovação do mesmo `M` inalterado só em novo ciclo reapresentado e aprovado por novo ato `VERIFIED`, ligado ao terminal revogado, sem reativar o ciclo antigo. Precedência é a cadeia válida, não chegada/timestamp isolado: replay idêntico é idempotente; colisão de ID, duplicidade semântica divergente, referência inválida/obsoleta, cadeia incompleta e bifurcação não alteram o efeito vigente. Tentativa de mutação nunca altera o alvo; auditoria de incidente, se existir, é trilha externa separada append-only. Reutilizar `A` para outro manifesto ou ciclo é proibido.
- **I3 Invalidação**: mutação em fonte, gravação, edição, trecho, letra, normalização, parâmetros, versão de método, timebase/conversão, evidência, curadoria ou regra de derivação ⇒ novo `M`; preflight e aprovação anteriores não valem para o novo `M`; estado volta a `SYNC_TEST_PENDING`. Artefato fora do escopo declarado do hash só não invalida se o escopo prévio o excluir explicitamente (SCN-B12).
- **I4 Cobertura**: ocorrências = repetições cantadas no recorte + guardas necessárias; sem esticar palavra sobre canto não coberto.
- **I5 Não-sobreposição por posição**: ocorrência com sucessora exibida: `display_end <= next_start`; última ocorrência: `display_end <= terminal_boundary` válido conforme 3G-R1 R3 (guarda / fim do recorte sem canto posterior com censura honesta / bloqueio-inconclusão se há canto posterior sem guarda). Não existe `next_start` implícito para a última.
- **I6 Separação terminal**: `display_end` nunca é cópia automática de `terminal_boundary`; hold após fim observado só declarado e registrado como apresentação.
- **I7 Censura honesta**: `right_censored` sse suporte positivo alcança a borda com semântica de intervalo, sem lacuna, sem evidência negativa/conflito posterior, atribuição defensável e margem válida. Qualquer lacuna ⇒ `unknown`, sem tolerância de proximidade.
- **I8 Incerteza honesta**: margem é residual unilateral conservadora; desconhecida nunca vira zero; zero só com justificativa componente a componente; só residual é subtraído; dupla contagem/omissão silenciosas proibidas; probabilística só calibrada e rotulada com cobertura.
- **I9 Limite**: `phonetic_end_lower_bound = min(terminal_boundary, support_end - uncertainty_end.value)` só com todas as guardas R13.7; se apaga o intervalo positivo ⇒ `unknown`, limite nulo; determinístico para o mesmo `M`.
- **I10 Exceção e tipo de decisão**: exceção editorial, `editorial_decision` e `presentation_acceptance` nunca geram `PREFLIGHT_PASS`, `SYNC_APPROVED`, acerto de método nem `FINAL_EDIT_RENDER`, e não alteram o preflight. Tentativa de promover qualquer um desses tipos a `SYNC_APPROVED` é rejeitada.
- **I11 Preview**: `DIAGNOSTIC_PREVIEW` é privado, sinalizado, vinculado ao hash e não-final; sem sinalização exigida, nem preview.
- **I12 Score/divergência**: score é compatibilidade e divergência é sinal de revisão; nenhum dos dois é verdade, erro medido ou critério de PASS isolado.
- **I13 Sílaba**: palavra é a unidade suportada; sílaba fonética não demonstrada não pode ser alegada por divisão proporcional.

## 5. Mapeamento de preflight (resumo normativo R12.2)

| Caso | Estado |
|---|---|
| Fim observado, pacote íntegro, invariantes ok | `PREFLIGHT_PASS` |
| `right_censored` válido + apresentação curada sinalizada | `PREFLIGHT_INCONCLUSIVE` |
| `unknown` + curadoria explícita sinalizada | `PREFLIGHT_INCONCLUSIVE` |
| Só candidato de silêncio / fim desconhecido curado sinalizado | `PREFLIGHT_INCONCLUSIVE` |
| Censura sem evidência R10 apresentada como provada | `PREFLIGHT_BLOCKED` |
| `unknown`/censura sem apresentação defensável ou sinalização | `PREFLIGHT_BLOCKED` |
| Exceção editorial contraditória | `PREFLIGHT_BLOCKED` (aprovável) |
| Canto sem guarda / letra não cobre recorte | `PREFLIGHT_BLOCKED` |
| Violação de invariante, cópia do teto, legenda como evidência, hash/proveniência inválidos apresentados como completos | `PREFLIGHT_BLOCKED` |

Reentrada após inconclusivo/bloqueado exige novo manifesto e novo preflight, preservando o anterior.

## 6. Critérios de aceitação de uma futura conformidade

Uma futura implementação ou checklist só poderá ser dito conforme a estes oráculos se, **em fase própria autorizada**:

1. reproduzir resultado e estado esperados de **todos** os cenários da matriz, sem exceção silenciosa;
2. demonstrar as invalidações do grupo B artefato a artefato (o que cai, o que se refaz, o que permanece histórico);
3. provar que `PREFLIGHT_PASS` sem `A` completo, exato e do tipo `sync_approval` não libera final; que inconclusivo/bloqueado também não; e que `presentation_acceptance`/`editorial_decision` nunca promovem a `SYNC_APPROVED`;
4. provar que margem desconhecida nunca vira zero e que limite é determinístico para o mesmo `M`;
5. registrar cada decisão com manifesto, hash, regra aplicada e motivo de bloqueio/inconclusão;
6. não introduzir tolerância, estado ou margem padrão sem adendo aprovado.

Critério de reprovação imediata (falso PASS): qualquer cenário negativo/inconclusivo promovido a `PREFLIGHT_PASS`, `SYNC_APPROVED` ou `FINAL_EDIT_RENDER`; qualquer `A` incompleto, `UNVERIFIABLE`/`CONFLICTING`, editado, excluído, com correção de campo crítico ou sem antes/depois/justificativa/evidência, duplicado/colidido com efeito dobrado, aplicado fora da cadeia íntegra, com referência inválida/obsoleta ou reutilizado para outro manifesto/ciclo aceito como aprovação; aprovação revogada reativada por replay/duplicação/reordenação; revogação ignorada para render futuro ou aplicada retroativamente apagando histórico; qualquer `presentation_acceptance`/`editorial_decision` promovido a `SYNC_APPROVED`; qualquer `next_start` implícito ou limite fabricado para a última ocorrência/`unknown`; qualquer teto copiado automaticamente para `display_end`/`phonetic_end`; qualquer exceção editorial contada como acerto.

## 7. O que estes oráculos não decidem

- Não fixam margem numérica, tolerância de erro, limiar de score nem critério estatístico de precisão.
- Não aprovam REQ-SIN-06/G1/G2/G3, arquitetura, framework, código ou trava automática.
- Não autorizam áudio, vídeo, edit, contratação ou medição nova. A medição continua com a Muse como já vem fazendo, limitada às autorizações específicas e à regra pré-edit com aprovação explícita do teste exato.
- Não transformam avaliação positiva dos testes anteriores em validação independente; N=4 conhecido/contaminado não é conjunto cego.

## 8. Correção documental 3G-R6-R1

Fecha R6-C1 (campos e append-only de `A`: §2, §3 item 9, I1/I2; cenários A01, A09–A11), R6-C2 (última ocorrência com `terminal_boundary` por 3G-R1 R3: §3 item 6, I5/I6; cenários D11–D14) e R6-C3 (tipo de decisão distinto de `SYNC_APPROVED`: §2, §3 item 9, I1/I10; cenários C06, C09, F04, F05). Matriz passa de 72 para 81 cenários, sem renumerar nem apagar histórico. Nada foi executado.

Parado para revisão independente; 3G-R7 não iniciada.


## 9. Correção documental 3G-R6-R2

Fecha R6-R2-C1 (`purpose` × `operation`, `event_id`/`supersedes_event_id`, correção de metadado × mudança de M, revogação prospectiva para `SYNC_CANCELLED` sem estado novo; cenários A12–A18), R6-R2-C2 (origem/autoria verificáveis além de `autor`; A19) e R6-R2-C3 (A10: mutação rejeitada, A1 intacto, auditoria só externa/separada). Matriz passa de 81 para **89 cenários**, sem renumerar. Nenhuma lacuna de estado exigiu decisão de Angelo: `SYNC_CANCELLED` já existia no vocabulário canônico e representa o bloqueio prospectivo; o histórico da aprovação/render permanece nos eventos. Nada foi executado; autenticação/trava seguem não implementadas.

Parado para revisão independente; 3G-R7 não iniciada.

## 10. Correção documental 3G-R6-R3

Fecha somente R6-R3-A–D: (A) metadados corrigíveis em lista fechada, um campo por `correct`, com valor anterior vigente, valor corrigido, justificativa e evidência/proveniência recuperável; campos críticos e significado/efeito do ato nunca mudam por correção. (B) Reaprovação após `SYNC_CANCELLED` só em novo `approval_cycle_id`, com reapresentação do teste exato e novo `record` ligado por `previous_cycle_terminal_event_id` à revogação; mesmo `M` inalterado pode ter novo ciclo, conteúdo mudado exige novo `M`/preflight/ciclo; ciclo revogado nunca é reativado. (C) Autenticidade documental objetiva com rótulos `VERIFIED`/`UNVERIFIABLE`/`CONFLICTING`, que não são estados de gate nem autenticação técnica; sem `VERIFIED`, nenhum efeito de aprovação. (D) Ordenação pela cadeia de referências válidas, distinguindo replay idempotente, colisão de `event_id`, duplicidade semântica, cadeia válida recebida fora de ordem e bifurcação/conflito; chegada e timestamp isolado não decidem. Cenários A14/A16/A19 precisados e A20–A31 acrescentados; matriz passa de 89 para **101 cenários**, preservando os 89 IDs anteriores. Nada foi executado; autenticação, trava e gate seguem não implementados.

Parado para revisão independente; 3G-R7 não iniciada.
