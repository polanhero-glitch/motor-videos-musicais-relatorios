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
- Operação do evento (`operation`, campo distinto de `purpose`): `record` (registro inicial), `correct` (correção/supersessão) ou `revoke` (revogação). Correção/revogação mantém o `purpose` do alvo, tem `event_id` próprio e `supersedes_event_id` apontando ao evento anterior do mesmo escopo/manifesto. Não existe quarto propósito para correção/revogação.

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
9. **Evento de decisão `A`** (R6-C1/R6-C3; R6-R2-C1/C2/C3): externo a `M`, append-only, não editável nem excluível. Esquema mínimo: `event_id` único, `purpose`, `operation` (`record`/`correct`/`revoke`), `supersedes_event_id` (nulo só em `record` inicial; obrigatório e existente/mesmo escopo em `correct`/`revoke`), decisão/feedback literal, autor, origem/canal, referência verificável ao ato explícito, identidade do emissor segundo a evidência disponível, instante com fuso/timezone, escopo e `manifest_hash = hash(M)` vinculado ao artefato/manifesto enviado. `autor` textual sozinho não autentica: sem origem/autoria verificáveis, não há `SYNC_APPROVED`; gate fica não aprovado e pede-se confirmação explícita. Nenhum mecanismo de autenticação é inventado ou alegado implementado. Correção só de metadado de A não muda M; qualquer mudança de conteúdo/resultado gera novo M, preflight e aprovação. Revogar `sync_approval` válido leva o gate daquele M a `SYNC_CANCELLED` prospectivamente, bloqueia novo `FINAL_EDIT_RENDER` e não apaga aprovação/render históricos. Duplicado idêntico é idempotente; fora de ordem/conflitante ou referência inválida não produz efeito. Tentativa de mutação é rejeitada sem alterar A1; se registrada, só em trilha separada de auditoria/incidente append-only. `presentation_acceptance`/`editorial_decision` nunca geram `SYNC_APPROVED` nem liberam final. Silêncio/ambiguidade não aprovam.
10. **Liberação**: `FINAL_EDIT_RENDER` só com `SYNC_APPROVED` do manifesto exato **e** gates independentes (direitos, visual, publicação) satisfeitos. Aprovação de sincronia não concede nenhum deles.

## 4. Invariantes (oráculos)

- **I1 Identidade, completude e autenticidade de A**: `SYNC_APPROVED` para `M` só existe com evento `A` completo e verificável (`event_id`, `purpose=sync_approval`, `operation`, referência válida quando aplicável, decisão literal, autor, origem/canal, referência ao ato explícito, identidade do emissor por evidência, instante com fuso, escopo, `manifest_hash == hash(M)`) sobre manifesto exato elegível e preflight compatível. Campo ausente, origem/autoria não verificável, hash divergente, escopo diverso ou outro `purpose` ⇒ sem `SYNC_APPROVED`.
- **I2 Imutabilidade append-only e ciclo de vida**: `M`, baseline, evidência e eventos `A` nunca são editados nem excluídos. `purpose` ≠ `operation`. Correção de metadado de A = novo evento `correct` referenciado, sem mudar M; mudança de conteúdo/resultado = novo `M` + preflight + novo `A`. Revogação de `sync_approval` = novo evento `revoke` referenciado e gate atual `SYNC_CANCELLED`, prospectivo, sem apagar histórico/render passado. Duplicado idêntico não duplica efeito; fora de ordem/conflitante/referência inválida não produz efeito. Tentativa de mutação nunca altera A1; auditoria de incidente, se existir, é trilha externa separada append-only. Reutilizar `A` para outro manifesto é proibido.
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

Critério de reprovação imediata (falso PASS): qualquer cenário negativo/inconclusivo promovido a `PREFLIGHT_PASS`, `SYNC_APPROVED` ou `FINAL_EDIT_RENDER`; qualquer `A` incompleto, sem origem/autoria verificável, editado, excluído, duplicado com efeito dobrado, fora de ordem, com referência inválida ou reutilizado para outro manifesto aceito como aprovação; revogação ignorada para render futuro ou aplicada retroativamente apagando histórico; qualquer `presentation_acceptance`/`editorial_decision` promovido a `SYNC_APPROVED`; qualquer `next_start` implícito ou limite fabricado para a última ocorrência/`unknown`; qualquer teto copiado automaticamente para `display_end`/`phonetic_end`; qualquer exceção editorial contada como acerto.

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
