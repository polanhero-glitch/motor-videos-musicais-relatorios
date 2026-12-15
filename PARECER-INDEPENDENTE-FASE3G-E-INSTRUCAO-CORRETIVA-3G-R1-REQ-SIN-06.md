# Parecer independente — Fase 3G e instrução corretiva 3G-R1

Data: 2026-12-15
Commit revisado: 93937c442a0aaaa54b9855dda83eeb24d2119091

## 1. Veredito

**Fase 3G aprovada com ressalvas técnicas obrigatórias antes de qualquer implementação.** A especificação cobre contratos por ocorrência, repetição, letra integral do recorte, baseline imutável, curadoria versionada, conflitos, incerteza, manifesto pré-edit, gate humano, interfaces conceituais e plano de testes. A matriz de 20 requisitos distingue, em geral, evidência qualitativa, hipótese, requisito parcial e item não testado.

O método aprovado por Angelo continua sendo evidência perceptiva de sincronização assistida de palavras em três vozes. Não valida sílabas fonéticas, desempenho estatístico geral, trava automática nem REQ-SIN-06/G1/G2/G3.

## 2. Achados positivos

- A ocorrência cantada, e não a palavra abstrata, é a unidade; repetições e palavras-guarda são preservadas.
- A cobertura da letra no recorte trata diretamente as falhas reais de repetição omitida e letra curta demais.
- Baseline automático e curadoria humana ficam em camadas distintas.
- Score CTC, RMS, F0, vozeamento e concordância mixagem×stem não são promovidos a ground truth.
- A regra pré-edit de Angelo está integrada à máquina de estados e vinculada ao manifesto.
- A especificação distingue bloqueio especificado de bloqueio implementado: a trava permanece manual.
- Não escolhe arquitetura, não altera E4 humano REV2 e não declara gates formais aprovados.

## 3. Correções obrigatórias — 3G-R1

### R1 — Evitar circularidade no manifesto e na aprovação

A seção 3 inclui no conteúdo hasheado do manifesto o hash do artefato de teste e também a decisão de Angelo com referência ao hash do próprio manifesto. Se a decisão e a referência forem incorporadas ao mesmo objeto cujo hash é calculado, cria-se dependência circular ou necessidade de mutação posterior.

Separar explicitamente:
- Manifesto imutável M: contém insumos, resultados, camadas, regras, invariantes e hash/identidade do artefato de teste enviado. Seu hash é calculado uma única vez após congelamento.
- Evento de aprovação A: registro append-only externo ao manifesto, contendo decisão/feedback, autor, instante, escopo e manifest_hash = hash(M).
- A aprovação é válida somente se A referencia exatamente M e o artefato enviado corresponde ao hash declarado em M.
- Revisão cria M2 e novo evento; nunca altera M1 nem A1.
- Não incluir a própria aprovação nem seu hash de referência dentro do conteúdo que determina o hash de M.

### R2 — Separar prévia diagnóstica de render final

O fluxo exige produzir e enviar a Angelo um teste audiovisual antes da aprovação, mas a interface de render/auditoria diz que render só consome timeline aprovada. Isso pode bloquear a própria produção do teste obrigatório.

Definir duas operações distintas:
- DIAGNOSTIC_PREVIEW: prévia audiovisual para avaliação de sincronia, permitida antes de SYNC_APPROVED, vinculada a manifesto pendente e marcada como não final/não publicável.
- FINAL_EDIT_RENDER: render da edit, permitido somente após SYNC_APPROVED para o manifesto exato e após os gates independentes de licença/uso e aprovação visual/publicação aplicáveis.
- A prévia não é edit final nem autorização de distribuição. O teste contém o áudio exigido por Angelo e permanece privado/local, salvo instrução expressa distinta.

### R3 — Definir a fronteira terminal da última ocorrência

A invariante display_end <= next_start não define next_start para a última ocorrência. Definir terminal_boundary/clip_display_limit com origem e regra explícitas: guarda válida, limite do recorte com censura, ou bloqueio inconclusivo quando nenhum limite puder ser estabelecido. Nunca inventar fim fonético. Incluir testes para recorte com guarda, sem guarda, última palavra censurada e ocorrência única.

### R4 — Completar proveniência de valores derivados

A lista de origin cobre estimativas CTC, candidatos acústicos e curadoria humana, mas o contrato exige origem para valores textuais e de exibição. Acrescentar origens explícitas para texto literal/transcrição e fonte de conferência; normalização textual e versão da regra; transformação temporal determinística; derivação/versionamento de display_start e display_end; adjudicação humana, separada de correção individual. Cada derivado aponta para entradas e regra/versão. Não classificar transformação determinística como curadoria humana.

### R5 — Resolver semântica de liberação e estados inconclusivos

Definir resultado de preflight independente do gate: PREFLIGHT_PASS, PREFLIGHT_BLOCKED e PREFLIGHT_INCONCLUSIVE, com causas e regra de reentrada. Isso não substitui os estados SYNC_* nem permite aprovação automática. Pacote inválido não pode ser enviado como aprovável; pacote completo com incertezas explícitas pode ser enviado a Angelo se não houver bloqueio duro; falta de licença/escopo bloqueia processamento e prévia.

### R6 — Ajustar a matriz de rastreabilidade

Rever R6: observação de separação baseline/curadoria nos pilotos não prova imutabilidade/versionamento implementados. Rever R12: zero sobreposições no piloto Gal é observação daquele recorte, não teste geral do invariante. Para cada linha, separar observação qualitativa, contrato especificado, teste automatizado executado e garantia implementada.

## 4. Próximo passo publicado: Fase 3G-R1

Autoriza-se somente correção documental pontual dos seis itens: adendo corretivo à especificação preservando a versão histórica; atualização da matriz sem apagar histórico; atualização do fechamento, README e snapshot do estado.

## 5. Limites da 3G-R1

Permitido: leitura e edição de documentos, tabelas/diagramas conceituais, correção de contratos e matriz, atualização de README/estado.

Proibido: arquitetura/framework; código/protótipo; implementação de gate/render; execução de código; abrir, ouvir, copiar, hashear ou processar áudio; novo stem, teste, música, vídeo ou edit; downloads/instalações; corpus/validação humana/anotadores; contatos, contratação ou gastos; alteração do E4 humano REV2.

A regra pré-edit permanece obrigatória. Nenhuma nova edit está autorizada.

## 6. Gate de parada

Após publicar o adendo, matriz e fechamento corrigidos, README e estado, Muse deve parar. A próxima revisão decidirá se a especificação está pronta para discussão separada de arquitetura e autorização de implementação. Este parecer não autoriza arquitetura nem implementação.

REQ-SIN-06 e G1/G2/G3 permanecem pendentes.