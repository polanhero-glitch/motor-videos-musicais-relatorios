# E4-NH — plano dos Métodos A/B, esquema de dados e tolerâncias pré-declaradas

Preparado antes de qualquer acesso a áudio, para que nenhuma regra seja escolhida depois de ver resultados. Referência de IA nunca é chamada humana; concordância A/B não é ground truth.

## Método A — Muse (computacional, reproduzível)

- Transcrição automática com faster-whisper já presente no ambiente (sem instalar dependências), seguida de alinhamento forçado palavra a palavra quando tecnicamente adequado; segmentação silábica derivada por regra fonológica PT-BR documentada, declarada como derivação, não como escuta.
- Registrar: ferramenta/modelo e versão, licença, parâmetros, transcrição de entrada/saída, logs, hash do áudio de entrada e limitações.
- Texto publicado da letra é hipótese lexical, nunca prova do que foi cantado; divergência transcrição × letra é registrada, não corrigida em silêncio.
- Ataque/núcleo/cauda/fim de fonação só são afirmados se o método sustentar; caso contrário, campos marcados indeterminados.

## Método B — ChatGPT (independente, a viabilizar)

- Mesmo arquivo autorizado, identificado por SHA-256, sem acesso à saída A nem a este plano de resultados (o esquema de dados é compartilhado; os valores, não).
- Método distinto do A, explicitado pelo próprio ChatGPT, com modelo/capacidade efetivamente usados, entrada, procedimento e limitações.
- Sem alegação de escuta humana. Se a interface não permitir análise direta suficiente, declarar indisponibilidade sem inventar timestamps; nesse caso o subpiloto para sem segunda anotação simulada.

## Esquema de dados comum (por ocorrência)

`id_persistente`, `item_id`, `camada_vocal`, `texto_hipotese`, `silaba_hipotese`, `inicio_s`, `fim_s`, `incerteza_inicio_s [min,max]`, `incerteza_fim_s [min,max]`, `fenomenos` (melisma/elisão/backing/sobreposição/dúvida), `metodo`, `confianca_declarada`. Timebase em segundos do arquivo autorizado; offset de recorte registrado à parte. Saídas A e B versionadas, imutáveis e com hash antes da comparação.

## Tolerâncias pré-declaradas (antes de qualquer resultado)

- Concordância de início de palavra: diferença absoluta ≤ 0,100 s.
- Concordância de início de sílaba: diferença absoluta ≤ 0,080 s.
- Justificativa: quadro de vídeo a 30 fps ≈ 0,033 s; tolerâncias de ~3 e ~2,4 quadros distinguem erro perceptível em tela de ruído de marcação, sem prometer precisão perceptiva humana.
- Taxas só são calculadas com estas tolerâncias; divergência acima delas é listada ocorrência a ocorrência. Nenhuma média silenciosa na adjudicação modelar; divergência sem solução defensável permanece ambígua.

## Comparação e adjudicação modelar

Congelar A e B com hashes → comparar por ocorrência/campo → tabela de concordâncias/divergências → registro de adjudicação modelar citando A, B, método, justificativa e incerteza. Conclusão separa viabilidade técnica de validade perceptiva. Não aprova G1, não satisfaz REQ-SIN, não altera E4 REV2.
