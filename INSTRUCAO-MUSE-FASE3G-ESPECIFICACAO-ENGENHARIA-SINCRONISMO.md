# Instrução à Muse — Fase 3G: especificação de engenharia implementável do sincronismo

Data: 2026-12-15  
Base: parecer independente da Fase 3F e commit 5c0b8b803d76b5ee0e083d2ab33ba6658326b969.

## Objetivo

Transformar o método de sincronização assistida aprovado perceptivamente por Angelo e o gate obrigatório pré-edit em uma especificação de engenharia implementável, **independente de tecnologia**, rastreável e testável. Esta fase não implementa o motor nem escolhe arquitetura/framework.

A aprovação perceptiva em três vozes deve ser registrada como evidência qualitativa de utilidade prática para sincronização assistida de palavras. Não a promover a validação científica, estatística, fonética silábica ou aprovação formal de REQ-SIN-06/G1/G2/G3.

## Entregáveis obrigatórios

### 1. Especificação de dados e proveniência por ocorrência

Definir um contrato conceitual para cada evento/ocorrência contendo, quando aplicável:

- identificador estável da gravação, edição, trecho e ocorrência;
- texto literal cantado e forma normalizada usada no alinhamento, sem apagar a forma original;
- palavra como unidade atualmente suportada; sílaba fonética somente quando houver anotação/identificação efetiva, nunca por divisão ortográfica presumida;
- índice de ocorrência para repetições, elisões, repetições parciais e palavras-guarda;
- início/fim em unidade temporal explícita e conversão rastreável para amostras/frames;
- tipo de fronteira (início consonantal, início de vozeamento/núcleo, continuidade de núcleo/melisma, fim fonético/lexical, cauda de reverberação), sem colapsá-los num único timestamp;
- origem de cada valor: baseline CTC, mixagem, stem, candidato acústico, curadoria manual ou adjudicação;
- confiança/score com semântica declarada, incerteza, intervalo, censura, ambiguidade e conflito;
- autor, motivo, instante, versão anterior e posterior de toda correção humana.

Preservar baseline automático imutável. Correção manual deve ser camada versionada, nunca sobrescrita silenciosamente.

### 2. Manifesto imutável do teste pré-edit

Definir identidade/hash do pacote aprovado, cobrindo ao menos:

- arquivo exato de áudio e gravação/edição, origem e escopo autorizado;
- recorte e timebase;
- letra original, letra normalizada e lista ordenada de ocorrências/repetições;
- versões de modelos, tokenizer, código/procedimento e parâmetros;
- resultados baseline, mixagem/stem e curadoria;
- incertezas, conflitos e censuras;
- artefato de teste enviado a Angelo e sua versão/hash.

A aprovação deve apontar para o manifesto completo. Alteração de qualquer insumo que possa mudar a sincronização invalida a aprovação e retorna a `SYNC_TEST_PENDING`. Não tratar nome de arquivo ou hash isolado do vídeo como identidade suficiente.

### 3. Pipeline conceitual e precedência

Especificar etapas, entradas, saídas e condições de parada:

1. validar origem/acesso e escopo de uso;
2. identificar gravação, edição e recorte;
3. conferir letra e todas as ocorrências cantadas;
4. executar/registrar baseline de alinhamento;
5. obter vistas de mixagem e stem apenas quando legitimamente disponíveis;
6. gerar candidatos acústicos auxiliares;
7. comparar sem assumir que mixagem ou stem é sempre a fonte correta;
8. preservar conflitos e incertezas;
9. aplicar curadoria humana versionada;
10. validar invariantes e montar o teste pré-edit;
11. enviar a Angelo e aguardar decisão explícita;
12. liberar somente a edit vinculada à versão aprovada.

Score CTC e divergência mixagem×stem são sinais de revisão, não verdade nem decisão automática. RMS, F0, vozeamento ou onset isolados não provam início/fim de sílaba. Não usar Whisper como relógio final nem repartir duração de palavra proporcionalmente entre sílabas.

### 4. Máquina de estados e autorização

Formalizar estados, transições, eventos e responsáveis:

- `SYNC_TEST_PENDING`
- `SYNC_TEST_SENT`
- `SYNC_REVISION_REQUESTED`
- `SYNC_APPROVED`
- `SYNC_REJECTED`
- `SYNC_CANCELLED`

A edit é proibida em todos os estados, exceto `SYNC_APPROVED`, e mesmo nesse caso apenas para o escopo e manifesto exatos aprovados. Silêncio não aprova; feedback ambíguo não avança; revisão solicitada mantém a edit bloqueada. Qualquer alteração relevante após aprovação invalida-a. Separar aprovação de sincronização, autorização de uso/licença, aprovação visual e autorização de publicação/distribuição.

### 5. Invariantes e falhas

Definir comportamento verificável para:

- letra incompleta ou repetição ausente;
- ocorrência sem pareamento mixagem×stem;
- áudio/edição/trecho sem identidade ou escopo lícito;
- score ou sinal acústico inválido/ausente;
- divergência entre fontes;
- fronteira fora do recorte ou censurada;
- timebase, padding, crop ou conversão de frames inconsistente;
- sobreposição de exibição (`display_end <= next_start`);
- evento sem origem/proveniência;
- aprovação sem manifesto ou com hash divergente;
- qualquer mutação posterior ao teste aprovado.

Separar bloqueio operacional para revisão de um julgamento de que a sincronização está errada. Falha de evidência deve produzir estado inconclusivo/bloqueado, nunca correção silenciosa.

### 6. Interfaces conceituais

Descrever contratos, sem selecionar tecnologia, entre:

- ingestão e manifesto de mídia;
- alinhamento/curadoria;
- timeline de eventos;
- texto shaped e mapeamento futuro sílaba→clusters;
- prévia/teste de sincronia;
- gate de aprovação;
- render e auditoria.

O mapeamento silábico deve respeitar shaping único, clusters e ligaduras; não implementar nem presumir solução ainda não demonstrada.

### 7. Plano de testes futuro

Especificar testes unitários, integração, regressão e auditoria para provar cada invariante, incluindo casos positivos, negativos, bordas, repetições, melisma, elisão, rubato, backing vocals, sobreposição, reverberação e conflito mixagem×stem. Distinguir testes que podem ser automatizados de julgamentos auditivos humanos.

Não fixar tolerâncias numéricas novas. ±100 ms para palavra e ±80 ms para sílaba permanecem propostas históricas não aprovadas. Métricas futuras devem incluir N/unidade independente, erro assinado/absoluto, mediana/P90/P95, cobertura, ambiguidade, censura, correção manual e resultados por estrato.

### 8. Matriz de rastreabilidade

Relacionar cada requisito a:
- contrato/seção da especificação;
- evidência existente e seu limite;
- teste futuro necessário;
- estado (demonstrado no escopo, parcial, hipótese, não testado ou pendente);
- decisão ainda necessária de Angelo.

## Correção do estado do repositório

Atualizar README e ESTADO-ATUAL-DO-PROJETO.md para refletir 15/12/2026 e Fase 3F concluída. O estado deve começar com um snapshot curto e autoritativo:
- método aprovado perceptivamente por Angelo em três vozes para sincronização assistida de palavras;
- regra permanente pré-edit ativa;
- trava automática não implementada (checklist ainda manual);
- REQ-SIN-06 e G1/G2/G3 pendentes;
- Fase 3G documental como próxima etapa;
- nenhuma nova música/teste/vídeo/edit/implementação autorizada por esta instrução.

Preservar histórico. Não apagar blocos antigos; marcar claramente quando forem registros históricos superados, e apontar que o snapshot mais recente e os adendos cronologicamente posteriores prevalecem.

## Limites absolutos desta fase

Permitido: documentação, tabelas, diagramas, schemas ilustrativos, matriz de rastreabilidade, leitura de arquivos versionados e inspeção de código existente sem execução.

Proibido: escrever/alterar/executar código; implementar trava; escolher arquitetura/framework; instalar/baixar/atualizar dependências ou modelos; abrir, ouvir, copiar, hashear ou processar áudio; criar stem; executar teste acústico; ampliar corpus; produzir teste de sincronia, vídeo ou edit; contatar/recrutar/contratar anotadores; pedir cotações; gastar; publicar áudio, stems, vídeos privados ou letras integrais; alterar E4 humano REV2; declarar REQ-SIN-06/G1/G2/G3 aprovados.

A regra pré-edit da Fase 3F permanece obrigatória para toda futura edit solicitada por Angelo. Esta instrução não autoriza nenhuma edit.

## Fechamento

Publicar:
1. especificação de engenharia independente de tecnologia;
2. matriz de rastreabilidade;
3. parecer/resposta de fechamento da Fase 3G com limitações;
4. README atualizado;
5. ESTADO-ATUAL-DO-PROJETO.md atualizado.

Depois de publicar, parar. Não iniciar implementação nem outra fase sem revisão independente e decisão de Angelo.
