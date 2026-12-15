# Fase 3G-R1 — Correções documentais de engenharia do sincronismo (REQ-SIN-06)

Data: 2026-12-15. Escopo exclusivamente documental. Nenhum código foi escrito, alterado ou executado; nenhum áudio foi aberto, ouvido, copiado, hasheado ou processado; nenhum teste, vídeo ou edit foi gerado; nada foi baixado, instalado ou gasto. Nenhuma arquitetura ou framework é escolhido aqui.

Este adendo corrige pontualmente a [especificação da Fase 3G](FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md) conforme o [parecer independente da Fase 3G](PARECER-INDEPENDENTE-FASE3G-E-INSTRUCAO-CORRETIVA-3G-R1-REQ-SIN-06.md) (correções R1–R6 do parecer; não confundir com os requisitos R1–R20 da matriz). A especificação histórica da Fase 3G é preservada sem reescrita; onde este adendo e a Fase 3G divergirem, **este adendo prevalece**. A [matriz de rastreabilidade](FASE3G-MATRIZ-RASTREABILIDADE-SINCRONISMO-REQ-SIN-06.md) foi atualizada na mesma entrega, sem apagar o histórico.

Regra permanente ativa e inalterada: antes de toda edit, teste de sincronia com áudio da música/gravação/trecho exatos enviado a Angelo; edit só após aprovação explícita dele. Silêncio não aprova.

## R1 — Manifesto imutável e evento de aprovação separados (sem circularidade)

A §3 da Fase 3G incluía, no conteúdo hasheado do manifesto, a decisão de Angelo com referência ao hash do próprio manifesto — dependência circular. Fica substituído pelo modelo em dois objetos:

- **Manifesto imutável `M`**: contém somente insumos e resultados anteriores à decisão — identidade da gravação/edição e escopo autorizado, recorte, letra por ocorrência (com repetições e guardas), camadas de tempos e suas origens, regras e versões aplicadas, invariantes verificadas, resultado de preflight (R5) e identidade/hash do artefato de teste enviado. `M` é congelado antes do envio e seu hash `hash(M)` é calculado uma única vez, sobre esse conteúdo fechado.
- **Evento de aprovação `A`**: registro append-only **externo** a `M`, criado depois da decisão, contendo decisão/feedback literal de Angelo, autor, instante, escopo aprovado e `manifest_hash = hash(M)`. `A` não faz parte do conteúdo de `M`, não altera `M` e não é incluído em nenhum hash que `A` referencie.
- **Validade**: a aprovação vale somente se `A.manifest_hash` é exatamente `hash(M)` e o artefato efetivamente enviado a Angelo corresponde ao hash declarado em `M`. Divergência em qualquer um dos dois invalida a aprovação e retorna o gate a `SYNC_TEST_PENDING`.
- **Revisão**: qualquer correção cria um novo manifesto `M2` (encadeado a `M1` por referência, sem mutá-lo) e exige novo evento `A2`. `M1` e `A1` permanecem intactos como histórico.
- Canal e data do envio são metadados do evento de envio, também externos a `M`; o que `M` declara é a identidade do artefato, não o ato de enviar nem a decisão posterior.

## R2 — Prévia diagnóstica separada do render final

A Fase 3G exigia enviar um teste audiovisual antes da aprovação, mas a interface de render só consumia timeline aprovada — o que bloquearia o próprio teste obrigatório. Ficam definidas duas operações distintas:

- **`DIAGNOSTIC_PREVIEW`**: prévia audiovisual de avaliação de sincronia, **permitida antes** de `SYNC_APPROVED`, vinculada a um manifesto pendente (`M` congelado, ainda sem evento de aprovação válido). Deve ser marcada como teste diagnóstico, não final e não publicável; contém o áudio exigido por Angelo e permanece privada/local, salvo instrução expressa distinta dele. Produzir a prévia não é começar a edit.
- **`FINAL_EDIT_RENDER`**: render da edit, permitido **somente** após `SYNC_APPROVED` para o manifesto exato (R1) e após os gates independentes aplicáveis de licença/uso e de aprovação visual/publicação. Nenhum outro estado do gate libera esta operação.
- A prévia não é edit final, não concede autorização de distribuição/publicação e não aprova o visual. A interface de render da Fase 3G (§7, item 7) passa a ler-se como `FINAL_EDIT_RENDER`; a interface de prévia (§7, item 5) é o `DIAGNOSTIC_PREVIEW`.

## R3 — Fronteira terminal da última ocorrência

A invariante `display_end <= next_start` não define `next_start` para a última ocorrência exibida. Fica definido `terminal_boundary` (limite de exibição do recorte), com origem e regra explícitas, em ordem de preferência:

1. **Guarda válida**: se a sequência inclui palavra-guarda cantada após a última ocorrência exibida, `terminal_boundary = display_start` da guarda, e vale `display_end <= terminal_boundary` como nas demais.
2. **Limite do recorte com censura**: se nada é cantado após a última ocorrência dentro do recorte, `terminal_boundary` é o fim do recorte, a ocorrência é marcada `censored` com motivo “borda do recorte” e nenhum fim fonético é inventado — o fim exibido é limite de exibição, não medição de término vocal.
3. **Bloqueio inconclusivo**: se há canto após a última ocorrência sem guarda correspondente, ou se nenhum limite puder ser estabelecido, o pacote é inconclusivo/bloqueado (R5) e não é enviado como aprovável. É a regressão “único”: última palavra esticada sobre o verso seguinte.

Casos de teste futuros obrigatórios: recorte com guarda; recorte sem guarda e sem canto posterior (censura declarada); última palavra censurada na borda; ocorrência única no recorte; canto posterior sem guarda (bloqueio). Nenhum desses testes foi executado nesta fase.

## R4 — Proveniência completa de valores derivados

A lista de `origin` da Fase 3G (§2.4) cobre estimativas e curadoria, mas não texto nem derivados. Fica ampliada; todo valor temporal, textual ou de exibição tem origem, e valor sem origem é inválido e bloqueia:

- `ctc_baseline_mix`, `ctc_baseline_stem`, `acoustic_candidate` (descritor nomeado) — estimativas automáticas, como antes.
- `literal_text`: texto literal/transcrição como cantado, com fonte de conferência declarada (letra do projeto, escuta registrada, greedy como evidência fraca — nunca como fonte única).
- `text_normalization`: normalização textual (caixa, acentos, pontuação, expansão de repetições/guardas) com regra e versão declaradas; aponta para o `literal_text` de entrada.
- `deterministic_transform`: transformação temporal determinística (conversões tempo↔amostra↔frame, offset/padding, arredondamento declarado); aponta para entradas e regra/versão. **Não é curadoria humana** e não pode ser classificada como tal.
- `display_derivation`: derivação versionada de `display_start`/`display_end` a partir das fronteiras e da regra de exibição vigente, incluindo o corte pela próxima ocorrência e por `terminal_boundary` (R3); aponta para as fronteiras de entrada e a versão da regra.
- `human_curation`: correção individual registrada, sem mutar baseline.
- `adjudication`: decisão adjudicada entre estimativas/correções divergentes, **separada** de correção individual, com justificativa e referências às alternativas preservadas.

Cada valor derivado registra suas entradas (referências às ocorrências/valores de origem) e a regra/versão que o produziu, de modo que a auditoria reconstrua a cadeia sem adivinhar.

## R5 — Preflight independente do gate de aprovação

Fica definido o resultado de preflight, avaliado antes do envio e independente dos estados `SYNC_*` da Fase 3F/3G. Preflight não aprova sincronia, não substitui o julgamento de Angelo e não gera aprovação automática em nenhum caso:

- **`PREFLIGHT_PASS`**: pacote completo e íntegro — escopo/licença declarados, letra cobrindo tudo o que é cantado no recorte (repetições e guardas), proveniência completa (R4), invariantes de exibição satisfeitas incluindo `terminal_boundary` (R3), manifesto congelável (R1). Pode ser enviado a Angelo como teste aprovável.
- **`PREFLIGHT_BLOCKED`**: bloqueio duro — falta de licença/escopo (bloqueia processamento e prévia), letra incompleta face ao canto do recorte, valor sem origem, violação de invariante, hash divergente, canto posterior sem guarda. Pacote bloqueado **não pode** ser enviado como aprovável; a causa é registrada e a reentrada exige corrigir a causa e gerar novo manifesto.
- **`PREFLIGHT_INCONCLUSIVE`**: pacote completo, sem bloqueio duro, mas com incertezas explícitas que o método não resolve sozinho — por exemplo divergência mixagem×stem acima do sinal de revisão, score fraco/ausente, fronteira censurada, conflito preservado entre estimativas. Pode ser enviado a Angelo **com as incertezas exibidas de forma distinguível**, para ele julgar; nunca é convertido em aprovação automática nem escondido.

Reentrada: corrigir causa de bloqueio/inconclusivo cria novo manifesto `M2` e novo preflight; o resultado anterior permanece registrado. Os estados `SYNC_*` continuam governando somente a decisão de Angelo sobre um pacote que passou pelo preflight como `PASS` ou `INCONCLUSIVE` declarado.

## R6 — Evidência não é garantia (matriz)

A matriz foi revista linha a linha separando quatro coisas distintas: **observação qualitativa** (o que se viu nos pilotos, avaliador não cego, recortes específicos), **contrato especificado** (o que os documentos exigem), **teste automatizado executado** (nenhum, até aqui, para os contratos de engenharia) e **garantia implementada** (nenhuma — trava e gate seguem manuais/documentais). Em particular:

- Requisito R6 da matriz (baseline imutável + curadoria versionada): a separação observada nos pilotos é observação documental, não prova de imutabilidade/versionamento implementados.
- Requisito R12 da matriz (invariante de não sobreposição): zero sobreposições no piloto Gal é observação daquele recorte, não teste geral do invariante — e a fronteira terminal só foi definida agora (R3 deste adendo).

Nenhuma linha da matriz pode ser lida como garantia de comportamento de código que ainda não existe.

## Limites e parada

- Este adendo é documental: não implementa manifesto, hash, preflight, prévia, gate ou render; o checklist atual continua manual.
- Não aprova REQ-SIN-06 nem G1/G2/G3; não valida sílaba fonética nem acurácia estatística; E4 humano REV2 inalterado.
- Nenhuma nova música, teste, vídeo ou edit está autorizada por esta fase. A regra pré-edit continua obrigatória para a próxima edit solicitada.
- Parado para revisão independente. A próxima revisão decidirá se a especificação está pronta para discussão separada de arquitetura e autorização de implementação — que este documento não concede.
