# Prioridade reforçada — sincronismo acústico de palavra e sílaba

**Decisão de Angelo comunicada em 14/12/2026.** Esta diretriz reforça os requisitos REQ-SIN-01 a REQ-SIN-05 da Especificação Integrada v1; não os substitui, não aprova G1/G2/G3 e não autoriza implementação definitiva.

## Decisão central

O objetivo prioritário é sincronizar letra e música com precisão perceptiva, especialmente o início real de cada palavra e sílaba cantada. O pipeline deve combinar três fontes com papéis distintos:

1. **Sinal acústico / forma de onda:** localizar regiões candidatas de ataque e transições temporais, usando energia, derivadas, espectro, fluxo espectral, mudanças de envelope e outros descritores. A forma de onda é evidência temporal auxiliar; em uma mixagem, um pico ou salto de RMS não prova sozinho que uma sílaba começou. Instrumentos, consoantes fricativas, respirações, reverberação e sobreposição vocal podem deslocar ou mascarar o ataque.
2. **Modelo de voz / alinhamento fonético:** identificar o conteúdo vocal e propor a associação entre fonemas, palavras e sílabas cantadas, preservando a pronúncia realmente cantada. O modelo não deve simplesmente distribuir a duração da palavra proporcionalmente entre sílabas como se isso fosse medição acústica. Deve expor confiança, alternativas, limites e incerteza por evento.
3. **Correção humana:** fornecer a referência de verdade operacional para os eventos conferidos, com marcações independentes, trilha de auditoria e adjudicação quando necessário. Toda correção deve preservar o valor automático original, o valor corrigido, autor, motivo, timestamp, versão e incerteza.

**Princípio:** waveform orienta onde investigar; modelo de voz ajuda a dizer o que está acontecendo; anotação/correção humana confirma o tempo de referência. Nenhuma das três fontes isoladamente deve ser tratada como infalível.

## Aprendizado empírico que motivou o reforço

No E4-NH de “Chove Chuva”, o Método A (faster-whisper) atrasou a entrada das duas primeiras palavras em relação aos tempos ditados por Angelo: +1,740 s no início de “Chove” e +1,340 s no início de “Chuva”. O alinhador convergiu nas palavras seguintes. No segundo refrão/trecho repetido, a correção por padrão humano e inspeção computacional da onda deslocou “Chove” em −1,580 s e “Chuva” em −1,180 s. Esses dados mostram um risco concreto de alinhamento localmente errado, inclusive com confiança alta; não demonstram ainda uma solução geral nem que RMS detecte fonemas.

A correção humana disponível é parcial (quatro palavras de 23); a segunda correção foi inferida por repetição + onda, não ditada por Angelo. Não apresentar essas inferências como anotação humana integral.

## Requisitos reforçados e comportamento esperado

- Detectar candidatos de início/fim em múltiplas escalas e não apenas em frames/janelas grossas; permitir inspeção fina e ajuste subjanela.
- Alinhar voz/letra com consciência fonética e silábica, incluindo ataques consonantais, vogais sustentadas, melisma, elisão, síncope, rubato, respiração, backing vocal e sobreposição.
- Usar waveform e, quando útil, espectrograma/descritores para propor/refinar limites; não igualar pico de energia a início de sílaba sem evidência vocal.
- Produzir timestamps de palavra e sílaba separadamente, com intervalo de incerteza, confiança calibrada, proveniência do método e sinalização de conflito entre áudio, modelo e texto.
- Exibir no editor áudio/waveform, região vocal, texto, sílabas, onset proposto, incerteza e comparação A/B; permitir zoom, loop, reprodução local, nudges e edição de limites.
- Quando o modelo estiver deslocado, detectar inconsistências locais e evitar que um erro na entrada da frase arraste o restante. Não assumir offset constante nem convergência automática após a primeira palavra.
- Preservar correções humanas como dados de referência versionados, sem sobrescrever saída automática; medir erro antes/depois e custo de correção.
- Em frases repetidas, usar repetição como pista de consistência, nunca como substituto automático de conferência do trecho atual.
- Não declarar sincronismo validado sem referência humana independente e métrica temporal por palavra/sílaba, com casos ambíguos adjudicados.

## Plano de validação futuro

O próximo experimento específico de sincronismo deve comparar, no mesmo áudio autorizado e sem vazamento de resultados:

A. alinhador/modelo de voz isolado;
B. detecção acústica de candidatos + modelo de voz;
C. fluxo combinado com correção humana no editor.

A referência humana deve ser congelada antes da comparação. Relatar separadamente erro absoluto de início e fim, erro por sílaba e palavra, mediana, P90/P95, taxa de eventos fora da tolerância, falhas em entrada após instrumental, repetição, melisma e voz sobreposta, tempo de correção e concordância entre anotadores. A tolerância deve ser pré-declarada e aprovada antes do teste; não escolher limiar depois de ver os resultados. Avaliação de IA contra IA é exploratória e nunca substitui a referência humana.

## Limites e governança

- E4-NH é exploratório e não humano; não satisfaz REQ-SIN-05 nem G1.
- A correção humana parcial de Angelo é evidência de erro no trecho conferido, não referência completa do corpus.
- O Método B do ChatGPT foi declarado NÃO PRODUZIDO; não há comparação A/B.
- Não iniciar arquitetura definitiva, E3/E4 humano/E5 ou implementação por este documento. A Muse deve atualizar especificação/rastreabilidade e propor experimento controlado para aprovação, sem apagar documentos históricos.
