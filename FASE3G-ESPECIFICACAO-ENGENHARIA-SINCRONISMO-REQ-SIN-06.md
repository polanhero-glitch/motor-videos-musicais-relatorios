# Fase 3G — Especificação de engenharia implementável do sincronismo (REQ-SIN-06)

Data: 2026-12-15. Escopo exclusivamente documental. Nenhum código foi escrito, alterado ou executado; nenhum áudio foi aberto, ouvido, copiado, hasheado ou processado; nenhum teste, vídeo ou edit foi gerado; nada foi baixado, instalado ou gasto. Nenhuma arquitetura ou framework é escolhido aqui.

Base: parecer independente da Fase 3F (`34a7377`), instrução da Fase 3G (`ebb2869`), protocolo pré-edit da Fase 3F (`5c0b8b8`) e fechamento do método aprovado por Angelo em três vozes.

## 0. O que está aprovado, e o que não está

- **Aprovado perceptivamente por Angelo:** o método assistido de sincronização de **palavras** (letra conferida cobrindo o recorte + âncora CTC + refino de ataque + fim prolongado por continuidade vozeada + travas de revisão + invariante de exibição), julgado em Jorge Ben Jor, Chico Buarque e Gal Costa.
- **Regra permanente ativa:** antes de toda edit, teste de sincronia com áudio da música/gravação/trecho exatos enviado a Angelo; edit só após aprovação explícita dele, vinculada ao manifesto exato.
- **Não aprovado/não demonstrado:** validação científica ou estatística geral; fronteiras fonéticas de sílaba; trava automática em código (hoje checklist manual); REQ-SIN-06 formal; gates G1/G2/G3; arquitetura do motor.
- **Proibido como solução:** timestamp do Whisper como relógio final; pico de onda/onset isolado como início automático; divisão proporcional da duração da palavra entre sílabas; score CTC ou divergência mixagem×stem como verdade ou seleção automática da fonte correta.

Esta especificação define contratos que uma implementação futura deve satisfazer e como provar que satisfaz. Ela não autoriza implementação.

## 1. Princípios de engenharia

1. **Ocorrência, não palavra de dicionário.** A unidade é cada ocorrência cantada, na ordem, incluindo repetições, elisões, repetições parciais e palavras-guarda.
2. **Baseline imutável, curadoria em camadas.** Resultado automático nunca é sobrescrito; correção humana é camada versionada com autor, motivo e instante.
3. **Conflito é dado, não erro a esconder.** Divergências, incertezas, ambiguidades e censuras são preservadas e exibíveis.
4. **Fail-closed.** Falta de evidência bloqueia para revisão; nunca produz correção silenciosa nem aprovação automática.
5. **Aprovação é do manifesto, não do nome do arquivo.** Qualquer insumo que possa mudar a sincronia faz parte da identidade aprovada.
6. **Palavra ≠ sílaba.** Sílaba fonética só existe com anotação/identificação efetiva; agrupamento ortográfico nunca é apresentado como medição acústica.
7. **Separação de aprovações.** Sincronia, licença/uso, visual e publicação/distribuição são gates distintos; nenhum concede o outro.

## 2. Contrato de dados por ocorrência

### 2.1 Identidade

| Campo | Semântica | Obrigatório |
|---|---|---|
| `recording_id` | Identificador estável da gravação/edição exata (não só título da música) | Sim |
| `edit_id` | Identificador do trabalho/edit a que o teste pertence | Sim, quando houver edit |
| `clip_id` | Identificador do recorte dentro da gravação | Sim |
| `occurrence_id` | Identificador estável e único da ocorrência no recorte | Sim |
| `seq` | Posição ordenada da ocorrência na sequência cantada (inteiro crescente) | Sim |
| `rep_index` | Índice da repetição da mesma forma textual (1ª, 2ª, … ocorrência) | Sim |
| `role` | `normal`, `guard` (palavra-guarda de borda), `partial_repeat`, `elided` | Sim |

A chave de pareamento entre fontes é `(seq, texto_normalizado, rep_index)` — nunca proximidade temporal. Duas ocorrências com o mesmo texto são eventos distintos e nunca são fundidas.

### 2.2 Texto

| Campo | Semântica |
|---|---|
| `text_literal` | Texto como cantado/conferido, preservado sem normalização destrutiva |
| `text_normalized` | Forma usada no alinhamento (caixa, acentos, pontuação tratados por regra declarada e versionada) |
| `normalization_rule_version` | Versão da regra que gerou `text_normalized` a partir de `text_literal` |
| `unit` | `word` (suportado hoje) ou `phonetic_syllable` (só com anotação efetiva; ver §2.5) |
| `lyric_source` | Origem da letra e como foi conferida contra o canto do recorte |
| `coverage` | Declaração de que a sequência cobre tudo o que é cantado no recorte, incluindo repetições e guardas; `unresolved` bloqueia |

Regra de cobertura (lição “a flor”/“único”): a sequência de alinhamento tem de cobrir **tudo** o que é cantado dentro do recorte. Letra que termina antes do canto contido no recorte, ou omite repetição cantada, é defeito de entrada e bloqueia antes de qualquer alinhamento ser aceito.

### 2.3 Tempos e fronteiras

Cada ocorrência carrega fronteiras tipadas, sem colapsar num único timestamp:

| Fronteira | Significado |
|---|---|
| `consonant_onset` | Início do ataque consonantal, quando identificável |
| `voicing_onset` | Início do vozeamento/núcleo vocálico |
| `nucleus_continuation` | Intervalo de continuidade do núcleo/melisma, quando houver prolongamento |
| `phonetic_end` | Fim fonético/lexical da ocorrência |
| `reverb_tail_end` | Fim da cauda de reverberação, quando distinguível; nunca confundido com fim lexical |

Cada fronteira é um objeto com: `value` (tempo), `unit` explícita (segundos no timebase do recorte), `origin` (§2.4), `uncertainty` (intervalo ou declaração de ausência), `censored` (bool + motivo: borda do recorte, sobreposição, inaudível), `conflict` (referências às estimativas divergentes).

Conversões são rastreáveis e reversíveis em registro: tempo no recorte ↔ tempo na gravação (offset do recorte declarado) ↔ amostra (taxa de amostragem declarada) ↔ frame de vídeo (fps declarado, regra de arredondamento declarada). Padding, crop e qualquer deslocamento aplicado entram no manifesto; conversão sem esses parâmetros é inválida.

Intervalos de exibição derivados (`display_start`, `display_end`) são campos separados dos tempos fonéticos, com regra de derivação declarada e versionada. A invariante de exibição é sobre os campos de exibição (§6), não sobre os tempos fonéticos brutos.

### 2.4 Origem e proveniência de cada valor

`origin` ∈ {`ctc_baseline_mix`, `ctc_baseline_stem`, `acoustic_candidate` (com descritor nomeado: fluxo espectral, RMS, F0, vozeamento, onset), `human_curation`, `adjudication`}. Todo valor temporal, textual ou de exibição tem origem; valor sem origem é inválido e bloqueia.

Para cada estimativa automática registram-se: modelo e revisão, tokenizer, procedimento/código e versão, parâmetros relevantes, fonte de áudio (mixagem ou stem, com identidade do stem quando existir) e instante de geração. Para cada correção humana: autor, motivo, instante, valor anterior, valor posterior e referência à estimativa que ela corrige. Correções formam cadeia versionada; a versão vigente é derivada, nunca editada no lugar.

### 2.5 Sílaba (futuro, não demonstrado)

`unit = phonetic_syllable` exige: anotação ou identificação fonética efetiva registrada como origem, fronteiras próprias e incerteza própria. É proibido gerar sílabas por divisão ortográfica ou proporcional da palavra e apresentá-las como medidas. Enquanto não houver demonstração própria, o sistema opera em palavra e qualquer exibição silábica é hipótese não aprovada.

### 2.6 Score, confiança e incerteza

- Score CTC é **compatibilidade do alinhamento condicionado à sequência fornecida**, com definição matemática, denominador e normalização declarados e versionados. Não é probabilidade calibrada, não mede acurácia temporal e não aprova nada sozinho.
- Divergência mixagem×stem é sinal de revisão. Concordância entre mixagem e stem não é erro real contra referência independente, porque são duas observações do mesmo áudio.
- Limiares históricos exploratórios (divergência de início > 0,30 s; score médio < −5 nas duas fontes) permanecem **sinais de revisão**, não critérios validados de aprovação/rejeição.
- Incerteza é intervalo ou declaração explícita de ausência; ausência de incerteza registrada não significa certeza.
- Ambiguidade (duas leituras plausíveis) e conflito (fontes divergentes) são estados registrados por ocorrência, com resolução explícita ou permanência como inconclusivo.

## 3. Manifesto imutável do teste pré-edit

O pacote aprovado é identificado por um manifesto versionado cujo hash cobre, no mínimo:

1. identidade da gravação/edição, arquivo exato de áudio (hash), origem e escopo de uso autorizado;
2. recorte (início/fim na gravação), timebase, taxa de amostragem, padding/crop aplicados;
3. letra literal, letra normalizada + versão da regra, lista ordenada de ocorrências com `seq`/`rep_index`/`role` e declaração de cobertura;
4. modelos e revisões, tokenizer, procedimento/código e versão, parâmetros;
5. resultados baseline (mixagem e stem quando existirem), candidatos acústicos usados, conflitos, incertezas e censuras;
6. camadas de curadoria humana aplicadas, na ordem, com autores e motivos;
7. regra de derivação dos intervalos de exibição e resultado da validação de invariantes;
8. artefato de teste enviado a Angelo (identidade/hash e versão) e canal/data do envio;
9. decisão de Angelo: feedback literal, instante, escopo aprovado e referência ao hash do manifesto.

Regras:

- A aprovação aponta para o hash do manifesto completo. Hash isolado do vídeo ou nome de arquivo não são identidade suficiente.
- Alteração em qualquer item acima que possa mudar a sincronia cria novo manifesto, invalida a aprovação anterior e retorna o estado a `SYNC_TEST_PENDING`.
- O manifesto é imutável após o envio; correções geram nova versão encadeada à anterior, sem apagar a anterior.
- Áudio protegido, stems, vídeos privados e letras integrais não são publicados no repositório; o manifesto público é sanitizado (identidades e hashes, sem o conteúdo protegido), e o pacote completo permanece privado/local.

## 4. Pipeline conceitual e condições de parada

| # | Etapa | Entrada | Saída | Parada/bloqueio |
|---|---|---|---|---|
| 1 | Validar origem e escopo | Gravação candidata | Identidade + escopo autorizado registrados | Sem origem/escopo lícito documentado: parar, sem improvisar fonte |
| 2 | Identificar recorte | Gravação + intenção da edit | `clip_id`, offset, timebase | Recorte ambíguo ou sem timebase: bloquear |
| 3 | Conferir letra e ocorrências | Letra + canto do recorte | Sequência ordenada com cobertura declarada | Repetição ausente, cobertura `unresolved` ou canto fora da sequência: bloquear (lição “a flor”) |
| 4 | Baseline de alinhamento | Sequência + áudio | Estimativas CTC imutáveis com proveniência | Falha do alinhador ou score inválido/ausente: inconclusivo, não inventar tempos |
| 5 | Vistas mixagem/stem | Áudio; stem só se legitimamente disponível | Estimativas por fonte, pareadas por chave | Stem sem origem legítima: não gerar/usar; ocorrência sem pareamento: registrar, não fundir |
| 6 | Candidatos acústicos | Mixagem/stem + janelas do baseline | Candidatos de ataque/continuidade com descritor nomeado | Descritor isolado nunca decide início/fim; candidato fora da janela declarada é descartado com registro |
| 7 | Comparação e conflitos | Estimativas por fonte | Conflitos e incertezas por ocorrência | Divergência é sinal de revisão; nenhuma fonte é presumida correta |
| 8 | Curadoria humana | Conflitos + baseline | Camadas versionadas de correção | Correção sem autor/motivo: inválida |
| 9 | Validação de invariantes | Eventos vigentes | Relatório de invariantes (§6) | Violação: bloquear envio como “pronto”; apresentar incerteza a Angelo ou corrigir e revalidar |
| 10 | Montar teste pré-edit | Manifesto + artefato com áudio | Pacote versionado e hasheado | Manifesto incompleto: não enviar como teste aprovável |
| 11 | Decisão de Angelo | Teste enviado | Estado do gate (§5) | Silêncio/ambiguidade não avançam |
| 12 | Liberação da edit | `SYNC_APPROVED` + manifesto exato | Edit vinculada ao manifesto | Qualquer mutação posterior: volta a `SYNC_TEST_PENDING` |

Refinos permitidos dentro do método aprovado, sempre registrados: ataque consonantal por fluxo espectral/RMS restrito à janela do CTC; fim prolongado por continuidade vozeada (vozeamento + F0 estável) limitada pela próxima articulação. Ambos geram valores com origem própria e não apagam o baseline.

## 5. Máquina de estados do gate pré-edit

Estados: `SYNC_TEST_PENDING`, `SYNC_TEST_SENT`, `SYNC_REVISION_REQUESTED`, `SYNC_APPROVED`, `SYNC_REJECTED`, `SYNC_CANCELLED`.

| De | Evento | Para | Responsável | Edit |
|---|---|---|---|---|
| — | Nova edit solicitada / manifesto criado | `SYNC_TEST_PENDING` | Muse | Proibida |
| `SYNC_TEST_PENDING` | Teste com áudio enviado a Angelo, com manifesto | `SYNC_TEST_SENT` | Muse | Proibida |
| `SYNC_TEST_SENT` | Angelo pede melhoria/correção | `SYNC_REVISION_REQUESTED` | Angelo | Proibida; só o teste pode ser revisado |
| `SYNC_REVISION_REQUESTED` | Novo manifesto/teste enviado | `SYNC_TEST_SENT` | Muse | Proibida |
| `SYNC_TEST_SENT` | Aprovação explícita de Angelo ao manifesto exato | `SYNC_APPROVED` | Angelo | Liberada só a edit vinculada |
| `SYNC_TEST_SENT` | Rejeição explícita | `SYNC_REJECTED` | Angelo | Proibida |
| Qualquer | Cancelamento explícito | `SYNC_CANCELLED` | Angelo | Proibida |
| `SYNC_APPROVED` | Mutação em insumo do manifesto | `SYNC_TEST_PENDING` | Sistema/Muse | Proibida até nova aprovação |

Regras:

- Silêncio não aprova. Feedback ambíguo exige confirmação explícita e não muda o estado.
- Aprovação é específica: música, gravação/edição, trecho, letra, tempos e manifesto. Não transfere entre edits, recortes ou versões.
- `SYNC_APPROVED` libera apenas a edit correspondente; não concede licença, publicação/distribuição nem aprovação visual.
- Toda transição registra evento, responsável, instante, feedback literal quando houver e hash do manifesto vigente.
- Hoje o gate é operacional/manual. Uma implementação futura deve provar, com teste, que render/edit são efetivamente impedidos fora de `SYNC_APPROVED` (§8); até lá, nenhum documento deve afirmar bloqueio automático em código.

## 6. Invariantes e comportamento em falha

Bloqueio operacional para revisão ≠ julgamento de que a sincronização está errada. Falha de evidência produz estado inconclusivo/bloqueado, nunca correção silenciosa.

| Invariante | Verificação | Em violação |
|---|---|---|
| Cobertura da letra | Sequência cobre tudo o que é cantado no recorte, repetições e guardas incluídas | Bloquear antes do alinhamento aceito |
| Identidade e escopo | Gravação/edição/recorte identificados, origem e uso autorizados | Parar; não improvisar fonte |
| Pareamento | Cada ocorrência pareada entre fontes por `(seq, texto, rep_index)` ou marcada sem pareamento | Registrar; nunca parear por proximidade |
| Proveniência | Todo valor com origem; baseline imutável; curadoria versionada | Valor inválido; bloquear pacote |
| Fronteiras no recorte | Tempos dentro do recorte ou censurados com motivo | Fim censurado nunca é inventado/esticado |
| Timebase e conversão | Offset, amostragem, fps, padding/crop e arredondamento declarados e consistentes | Bloquear; conversão inconsistente invalida tempos derivados |
| Não sobreposição de exibição | `display_end <= next_start` para todas as ocorrências, incluindo a última exibida (limitada pela guarda ou censurada) | Bloquear render do teste como pronto (lição “único”) |
| Ordem e monotonicidade | `seq` crescente; exibição não retrocede sem registro de conflito | Bloquear para revisão |
| Score/sinal válido | Score com semântica declarada; descritores nomeados | Sinal inválido/ausente = inconclusivo, não zero nem aprovação |
| Divergência entre fontes | Divergência registrada por ocorrência | Sinal de revisão; resolução explícita ou inconclusivo |
| Manifesto íntegro | Hash do manifesto confere com insumos e artefato enviado | Aprovação inválida; volta a `SYNC_TEST_PENDING` |
| Imutabilidade pós-aprovação | Nenhuma mutação de insumo após `SYNC_APPROVED` | Invalida aprovação automaticamente no registro |

## 7. Interfaces conceituais (sem escolher tecnologia)

Contratos entre componentes, descritos por entrada/saída e garantias, sem framework, linguagem ou arquitetura:

1. **Ingestão → manifesto de mídia.** Recebe gravação candidata; devolve identidade, origem, escopo autorizado e hash, ou recusa motivada. Não processa o que não tem escopo.
2. **Alinhamento/curadoria.** Recebe sequência de ocorrências conferida + vistas de áudio legítimas; devolve estimativas com proveniência, conflitos e incertezas; aceita camadas de curadoria versionadas sem mutar o baseline.
3. **Timeline de eventos.** Fonte única dos eventos vigentes derivados (baseline + curadoria), com fronteiras tipadas e intervalos de exibição derivados por regra versionada. Consumidores não recalculam tempos por conta própria.
4. **Texto shaped.** Recebe texto literal/normalizado e, no futuro, mapeamento sílaba→clusters apenas quando houver sílaba fonética anotada. Shaping é único por unidade exibida; clusters e ligaduras são respeitados; nenhuma divisão presumida de glyphs. Solução silábica não é presumida nem implementada por esta especificação.
5. **Prévia/teste de sincronia.** Recebe timeline + manifesto; produz artefato com áudio para Angelo julgar, exibindo incertezas/censuras/curadoria de forma distinguível do automático.
6. **Gate de aprovação.** Recebe manifesto e decisão de Angelo; mantém a máquina de estados (§5) e responde, para uma edit e manifesto dados, apenas “liberada” ou “bloqueada + motivo”.
7. **Render e auditoria.** Render só consome timeline vinculada a manifesto `SYNC_APPROVED`; auditoria consegue reconstruir, a partir do manifesto e das camadas, quais tempos foram exibidos e por quê.

Nenhuma interface pode: apagar baseline, fundir ocorrências repetidas, inventar fim censurado, tratar score como verdade, ou liberar edit sem manifesto aprovado.

## 8. Plano de testes futuro (não executado nesta fase)

### 8.1 Automatizáveis

- **Unitários de contrato:** ocorrência sem origem rejeitada; repetição com `rep_index` distinto não funde; pareamento por chave, nunca por proximidade; conversão tempo↔amostra↔frame com offset/padding declarados e ida-e-volta registrada; `display_end <= next_start` incluindo última exibida e guarda; fim censurado não é esticado; mutação de insumo muda o hash do manifesto e invalida aprovação; silêncio/ambiguidade não transicionam o gate; edit bloqueada em todos os estados exceto `SYNC_APPROVED` com manifesto exato.
- **Integração:** letra sem repetição cantada bloqueia (regressão “a flor”); letra que termina antes do canto do recorte bloqueia (regressão “único”); divergência mixagem×stem gera conflito registrado, não escolha automática; score ausente/inválido gera inconclusivo; curadoria não altera baseline e é auditável; artefato de teste corresponde ao manifesto hasheado.
- **Regressão de casos difíceis:** melisma/vogal prolongada, elisão, rubato, backing vocals, sobreposição de vozes, reverberação longa, consoante fraca, entrada após introdução instrumental, repetição parcial, palavra cortada pela borda do recorte.
- **Auditoria:** reconstruir tempos exibidos a partir de manifesto + camadas; verificar que nenhum documento/artefato afirma trava automática, sílaba fonética ou validação que não exista.

### 8.2 Julgamento humano (não automatizável)

- Aprovação perceptiva do teste pré-edit por Angelo, edit a edit (gate permanente).
- Referência temporal independente/cega e adjudicação, se um dia a validação formal for autorizada e desenhada; anotadores, corpus reservado e gastos exigem decisão própria.
- Qualidade visual da edit, que é gate separado.

### 8.3 Métricas futuras, sem tolerância nova

Não se fixam tolerâncias novas. ±100 ms (palavra) e ±80 ms (sílaba) permanecem propostas históricas **não aprovadas**. Quando houver referência independente, reportar: N e unidade independente, erro assinado e absoluto por fronteira, mediana/P90/P95, cobertura, ambiguidade, censura, taxa e custo de correção manual, resultados por estrato (voz, gênero, melisma, elisão, backing, reverb) e intervalos de incerteza separados do erro contra ponto adjudicado.

## 9. Limites desta especificação

- Não escolhe arquitetura, framework, linguagem, modelo futuro ou fornecedor.
- Não implementa trava, gate, timeline ou render; o checklist atual continua manual.
- Não valida REQ-SIN-06/G1/G2/G3, não mede sílabas e não substitui o julgamento de Angelo por edit.
- Não autoriza nova música, teste, vídeo, edit, corpus, anotadores ou gastos.
- E4 humano REV2 permanece inalterado.

Parado para revisão independente. Nenhuma implementação ou outra fase sem revisão e decisão de Angelo.
