# Adendo corretivo ao fechamento do diagnóstico v2 — REQ-SIN-06 (Fase 3C)

**Data:** 2026-12-14. **Documento corrigido:** [FECHAMENTO-DIAGNOSTICO-V2-E-METODO-SINCRONIZACAO-REQ-SIN-06.md](FECHAMENTO-DIAGNOSTICO-V2-E-METODO-SINCRONIZACAO-REQ-SIN-06.md), publicado no commit `9ee434d8da8afe5d791ef6975cc675060e303584`, **preservado sem sobrescrita**. **Base:** [parecer independente do fechamento v2](PARECER-INDEPENDENTE-FECHAMENTO-V2-E-INSTRUCAO-FASE3C-REQ-SIN-06.md), commit `675522d3e1631eca27acb0a7c65dfa7140b97517`, correções C1–C5. Este adendo prevalece sobre as leituras corrigidas abaixo; o texto histórico continua válido no restante. Sem v3, sem teste acústico, sem vídeo, sem implementação. REQ-SIN-06 e G1/G2/G3 seguem pendentes.

## C1 — Linha 17 (“pra”): correção de interpretação e sinal

Na tabela v1×v2, `pra` (linha 17) passa de 18,82–19,50 s (v1) para 19,47–19,71 s (v2). Portanto **Δ início = +0,65 s** e **Δ fim = +0,21 s** (convenção Δ = v2 − v1).

A frase original da leitura — “o fim estava adiantado sobretudo onde havia silêncio antes do ataque real (‘pra’, −0,65 s)” — está **incorreta e retirada**: mistura início com fim e usa sinal oposto ao da tabela. Leitura corrigida: a v2 deslocou o **início** dessa palavra +0,65 s em relação à v1, aparentemente removendo um início prematuro associado ao silêncio no stem antes do ataque; o fim deslocou +0,21 s. Esses números são **mudanças entre versões**, não erro de fim nem erro absoluto medido contra referência independente.

## C2 — Deltas v1→v2 não são erros contra referência

Convenção explícita da tabela: **Δ = tempo v2 − tempo v1**, por fronteira (início/fim). Os deltas medem quanto a curadoria moveu cada fronteira; **não** medem erro temporal verdadeiro. Sem referência humana independente por evento, não se pode inferir acurácia a partir desses deltas.

Consequência para a coluna “classe do erro” e para a leitura do fechamento: expressões como “início atrasado/adiantado” só valem quando identificadas como (a) diagnóstico perceptivo de Angelo (começo um pouco atrasado, fim um pouquinho adiantado, palavra prolongada sumindo) ou (b) hipótese de curadoria a partir dos descritores. Não são erros medidos contra ground truth. O único erro contra referência humana parcial disponível continua sendo o das 4 palavras ditadas por Angelo (com margem ±0,15 s e o aviso dele de que pode errar por milissegundos).

## C3 — Último evento censurado pelo recorte

A linha 23 (`parar`, v2 24,58–25,00 s) termina no limite de 25,00 s do recorte autorizado. O fim é **censurado pelo limite do recorte / não avaliável**: não é duração nem fim medido, a palavra segue prolongada além do clipe. Esse evento **não** entra em métricas de erro de término nem em estatísticas de duração; só o início (24,58 s) é observável, e mesmo ele sem referência independente.

## C4 — Tolerâncias continuam proposta pendente

Os limites palavra ±100 ms e sílaba ±80 ms, citados no fechamento e em documentos anteriores, são **proposta pendente de aprovação de Angelo**, sem demonstração empírica. Não são critérios congelados, metas oficiais nem critérios de aprovação. Nenhuma taxa “fora de tolerância” calculada até aqui tem valor de veredito. A validação futura só poderá congelar tolerâncias depois de decisão explícita do proprietário, com justificativa operacional, **antes** de ver os resultados do conjunto reservado.

## C5 — O que “método consolidado” significa (e não significa)

O procedimento do fechamento é uma **receita exploratória reproduzível de assistência à curadoria humana**, não um algoritmo automático validado:

- inícios refinados entraram como constantes escolhidas após inspeção dos descritores restrita à janela do CTC — curadoria manual;
- fins finais foram valores arredondados, limitados pela próxima articulação e decididos evento a evento — curadoria manual;
- automático foi só a evidência: âncoras CTC com letra conhecida e descritores acústicos (pYIN F0/vozeamento/probabilidade, RMS, fluxo espectral) com candidatos de continuidade.

Portanto: “Wow, ficou MUITO bom” valida perceptivamente, neste recorte de 25 s/23 palavras e por avaliador não cego, o fluxo **evidência automática + curadoria localizada orientada por feedback humano**. Não prova automação, precisão geral, acurácia fonética nem generalização, e não aprova REQ-SIN-06 ou G1/G2/G3. Esta distinção deve acompanhar todos os resumos futuros (README, estado, apresentações).

## Estado após o adendo

Correções C1–C5 resolvidas documentalmente, histórico preservado. Os demais entregáveis da Fase 3C estão em [FASE3C-ESPECIFICACAO-VALIDACAO-RASTREABILIDADE-REQ-SIN-06.md](FASE3C-ESPECIFICACAO-VALIDACAO-RASTREABILIDADE-REQ-SIN-06.md). Parado para revisão independente.
