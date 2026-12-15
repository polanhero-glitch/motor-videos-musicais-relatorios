# Parecer independente do fechamento v2 e instrução de conclusão da Fase 3C — REQ-SIN-06

**Data:** 2026-12-14. **Commit revisado:** `9ee434d8da8afe5d791ef6975cc675060e303584`. **Escopo:** revisão documental do fechamento v2, sem audição independente dos arquivos privados, sem reprodução dos scripts e sem acesso aos arquivos locais apenas identificados por hash.

## 1. Veredito

**Aprovado com correções documentais obrigatórias; evidência exploratória promissora, não validação.**

O fechamento melhora substancialmente a rastreabilidade: registra feedback literal de Angelo, comparação v1/v2 por 23 palavras, hashes dos artefatos e entradas, parâmetros, distinção entre processamento automático e curadoria manual, limitações e proposta de avaliação. É especialmente correto declarar que a v2 não foi 100% automática e que a melhoria percebida ocorreu em um único recorte de 25 s, por avaliador que conhecia as versões anteriores.

O “Wow, ficou MUITO bom” é evidência perceptiva qualitativa relevante para esse recorte. Não prova precisão geral, acurácia fonética, automação, generalização, nem aprova REQ-SIN-06 ou G1/G2/G3.

Esta revisão é documental: não confirma por escuta que a v2 está sincronizada, nem reproduz independentemente a cadeia de processamento.

## 2. Correções obrigatórias no fechamento

### C1 — Corrigir a interpretação da linha 17 (“pra”)

A tabela define implicitamente `Δ = v2 − v1`. Na linha 17, `pra` passa de início 18,82 s para 19,47 s: **Δ início = +0,65 s**. O fim passa de 19,50 s para 19,71 s: **Δ fim = +0,21 s**.

O texto atual diz que “o fim estava adiantado sobretudo onde havia silêncio antes do ataque real (‘pra’, −0,65 s)”. Isso mistura início e fim e usa sinal oposto ao da tabela. Corrigir para descrever explicitamente que a v2 deslocou o início dessa palavra +0,65 s em relação à v1, aparentemente removendo o início prematuro associado ao silêncio; não chamar esse número de erro de fim nem de erro absoluto medido contra uma referência independente.

### C2 — Distinguir alteração v1→v2 de erro contra referência

Os deltas da tabela medem mudança entre versões, não erro temporal verdadeiro. Identificar a convenção de sinal no cabeçalho/nota da tabela e deixar explícito que sem referência humana independente por evento não se pode inferir acurácia a partir desses deltas. Evitar frases como “o início estava atrasado” quando o dado disponível só mostra que a v2 foi deslocada em relação à v1, a menos que a classificação venha do feedback humano e esteja identificada como tal.

### C3 — Último evento truncado

A linha 23 (`parar`) termina no limite de 25,00 s do recorte. Marcar o fim como **censurado pelo limite do recorte / não avaliável**, não como duração ou fim medido. Não usar esse evento para métricas de erro de término.

### C4 — Tolerâncias ainda não aprovadas

Os limites propostos de palavra ±100 ms e sílaba ±80 ms não foram aprovados pelo proprietário nem demonstrados empiricamente. Mantê-los identificados como **proposta pendente**, não como critérios congelados, metas oficiais ou critérios de aprovação. A futura validação só poderá congelá-los depois de decisão explícita e justificativa operacional.

### C5 — Delimitar o que “método consolidado” significa

O procedimento descrito é uma **receita exploratória reproduzível para assistência à curadoria**, não um algoritmo automático validado. Inícios inseridos como constantes após inspeção e finais ajustados evento a evento são curadoria manual. O relatório e o README devem manter essa distinção em todos os resumos.

## 3. Pontos fortes preservados

- Feedback humano literal e escopo privado do vídeo.
- Histórico v1 preservado e comparação por evento.
- Hashes dos arquivos locais, sem publicar áudio ou vídeo protegido.
- Separação honesta entre descritores automáticos e decisões manuais.
- Reconhecimento de limitações de pYIN/F0/RMS, mixagem versus stem, fronteiras lexicais, melisma, reverberação e timebase.
- Reconhecimento de que sílabas fonéticas ainda não foram medidas.
- Separação entre desenvolvimento e conjunto reservado futuro.

Não reescrever nem apagar os relatórios históricos da Fase 3A/3B ou os artefatos v1/v2. Correções devem ser feitas por revisão identificada/adendo, preservando o commit e o texto histórico.

## 4. Próxima ação autorizada: concluir a Fase 3C — somente documental

A Fase 3C já havia sido autorizada no parecer anterior. Esta instrução a mantém estritamente documental e incorpora as lições do fechamento v2.

Muse deve publicar:

1. **Adendo corretivo ao fechamento v2** resolvendo C1–C5, sem sobrescrever o arquivo original.
2. **Especificação operacional v2 reconciliada** que corresponda ao que realmente foi executado e separe claramente:
   - âncora CTC e seus limites;
   - início consonantal/ataque, início de vozeamento e início do núcleo;
   - continuidade vocálica/melisma;
   - fim fonético, fim lexical e cauda de reverberação;
   - papel auxiliar e limites de RMS, fluxo espectral, F0/vozeamento;
   - mixagem e stem como vistas concorrentes, preservando divergências;
   - lacunas, timebase, centralização de janelas, padding e conversão quadro→tempo;
   - confiança/incerteza, estados inconclusivos e necessidade de revisão humana.
3. **Reconciliação formal da divergência Fase 3A JSON × código**. O documento deve apontar, campo a campo, o que o JSON congelado especificava, o que o script executou e qual versão passa a descrever o experimento histórico. Não alterar retroativamente os critérios congelados nem declarar conformidade inexistente.
4. **Protocolo futuro de validação independente** com conjunto de desenvolvimento separado do conjunto reservado, anotação humana independente/cega, adjudicação, intervalo de incerteza, casos difíceis, métricas e regra de parada. Distinguir métricas de palavra de métricas de sílaba; sílaba só entra quando houver anotação fonética válida, não agrupamento ortográfico.
5. **Plano de obtenção de anotadores humanos** com opções, requisitos de competência, cegamento, conflito de interesse, privacidade, direitos e custo estimado apenas como planejamento. Angelo não será anotador; não contatar, contratar ou pagar ninguém sem autorização explícita.
6. **Matriz de rastreabilidade** ligando cada afirmação técnica à evidência disponível, à limitação e ao teste futuro necessário.
7. Atualizar README e estado do projeto, deixando claro que o fechamento v2 foi revisado com correções, mas REQ-SIN-06 permanece pendente.

### Métricas e avaliação a especificar — ainda não executar

- Erro assinado e absoluto por tipo de fronteira, em milissegundos.
- Mediana, P90 e P95 sempre acompanhados de N e distribuição por caso.
- Cobertura, taxa de eventos inconclusivos, falsos positivos/negativos de candidatos quando houver rótulos independentes.
- Taxa de eventos que exigem correção humana e tempo de correção.
- Resultados estratificados por fricativa inicial, consoante fraca, melisma, vibrato, ligação/elision, sobreposição, mascaramento instrumental e reverberação.
- Braços comparativos separados: CTC baseline; refino acústico automático sem curadoria; fluxo assistido com correção humana. Só o braço sem curadoria pode demonstrar automação.
- Tolerâncias numéricas permanecem pendentes de aprovação prévia de Angelo; não escolher limites depois de ver os resultados reservados.

## 5. Bloqueios e limites

Até nova decisão explícita de Angelo, esta instrução **não autoriza**:

- nova análise acústica ou ajuste de parâmetros;
- nova execução de scripts, novo áudio/stem ou ampliação do corpus;
- download/instalação de modelos, dependências ou ferramentas;
- geração de v3 ou qualquer novo vídeo;
- contratação, contato ou pagamento de anotadores;
- implementação definitiva, seleção de arquitetura ou mudança de gates;
- alteração do E4 humano REV2.

Não usar a reação positiva à v2 para declarar REQ-SIN-06, G1, G2 ou G3 aprovados. O subpiloto E4-NH continua separado do E4 humano REV2.

## 6. Critério de encerramento da Fase 3C

A Fase 3C só estará pronta para nova revisão independente quando os sete entregáveis da seção 4 estiverem publicados, as divergências históricas estiverem explicitamente rastreadas e todas as tolerâncias/decisões ainda não aprovadas estiverem marcadas como pendentes. Ao concluir, parar e solicitar revisão; não iniciar a validação experimental por conta própria.

**Decisão:** fechamento v2 aprovado com correções documentais obrigatórias. Próximo passo autorizado: conclusão documental da Fase 3C. REQ-SIN-06 e G1/G2/G3 permanecem pendentes.
