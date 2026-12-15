# E4-NH — correção com tempos humanos ditados por Angelo

**Data:** 2026-12-14 (America/Sao_Paulo)

Angelo assistiu ao vídeo final de conferência, avaliou **“Ficou bem ruim”** e entrou como referência humana parcial, como havia se oferecido. Ele ditou os tempos das quatro primeiras palavras do clipe (segundos relativos ao clipe de 25,0 s, trecho 26,2–51,2 s da faixa) e mandou corrigir com esses dados.

## Tempos ditados por Angelo × Método A publicado

| palavra | Angelo (humano) | Método A (faster-whisper) | erro do início A−humano | erro do fim A−humano |
|---|---|---|---|---|
| Chove | 2,2–3,3 | 3,940–4,840 | **+1,740 s** | **+1,540 s** |
| Chuva | 3,5–5,6 | 4,840–5,740 | **+1,340 s** | +0,140 s |
| Chove | 6,0–6,5 | 6,100–6,480 | +0,100 s | −0,020 s |
| Sem | 6,5–6,9 | 6,480–6,920 | −0,020 s | +0,020 s |

Nas quatro palavras conferidas: erro absoluto médio do início de **0,800 s** e do fim de **0,430 s** — médias dominadas pelas duas primeiras palavras. A terceira e a quarta já batiam dentro de 0,100 s; a primeira e a segunda estavam muito erradas, com o início mais de um segundo atrasado. A incerteza declarada pelo Método A não cobria esse erro: a palavra “chove” inicial tinha intervalo de início 3,64–4,24 s, e o tempo humano é 2,2 s, fora do intervalo. Confiança alta também não protegeu: “chuva” tinha confiança 0,98 e erro de início de 1,340 s.

## Correção aplicada

- Só onde há dado humano: as quatro palavras acima passam a valer pelos tempos de Angelo. Nenhum tempo novo foi inventado para o restante do trecho; as demais 19 palavras seguem como saída do Método A, sem validação humana, e devem ser lidas com essa ressalva.
- Sílabas dessas quatro palavras recalculadas por derivação proporcional PT-BR sobre os tempos humanos (derivação, não medição nem escuta): **cho** 2,20–2,86 · **ve** 2,86–3,30 · **chu** 3,50–4,76 · **va** 4,76–5,60 · **cho** 6,00–6,30 · **ve** 6,30–6,50 · **sem** 6,50–6,90.
- Histórico preservado: relatório e marcações originais do Método A não foram apagados nem reescritos; esta correção é registro à parte, e a [adjudicação](ADJUDICACAO-E4-NH.md) ganhou adendo apontando para cá.

## Aprendizado

- O erro concentrou-se no começo do trecho, na entrada do vocal após a introdução: o alinhador atrasou a primeira frase inteira e depois convergiu. Início de frase após trecho instrumental é ponto fraco a tratar com desconfiança e, quando possível, conferência humana ou método independente.
- Incerteza declarada e confiança do modelo não são garantia de acerto; sem referência humana, o Método A não pode ser promovido a verdade de sincronismo. É exatamente o risco que o E4 REV2 foi desenhado para medir.
- Angelo agora é referência humana **parcial** (4 de 23 palavras). Isso não completa o protocolo humano do E4 REV2 (dois anotadores independentes + adjudicador, referência congelada), não valida o restante do trecho e não aprova G1/G2/G3, que seguem pendentes.

## Vídeo corrigido

Vídeo local (não publicado neste repositório) com o áudio do trecho, as marcações corrigidas e destaque visual nas quatro palavras com tempo humano de Angelo, para nova conferência dele.
