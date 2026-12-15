# E4-NH — correção do segundo “chove chuva” por padrão humano + verificação

**Data:** 2026-12-14 (America/Sao_Paulo)

Angelo assistiu ao vídeo corrigido com os tempos humanos das quatro primeiras palavras e avaliou que o **segundo trecho de “chove chuva” estava muito atrasado**, mandando arrumar. Esta correção **não é tempo ditado por Angelo**: é inferência a partir do padrão humano que ele ditou no primeiro trecho, verificada computacionalmente na forma de onda. Sem escuta alegada.

## Calibração humana (primeiro trecho, ditado por Angelo)

Chove 2,2–3,3 · Chuva 3,5–5,6 · Chove 6,0–6,5 · Sem 6,5–6,9 (segundos do clipe). O Método A errou o início das duas primeiras por +1,740 s e +1,340 s e já batia na terceira e na quarta (ver [CORRECAO-HUMANA-ANGELO-E4-NH.md](CORRECAO-HUMANA-ANGELO-E4-NH.md)).

## Segundo trecho: Método A × correção por padrão

| palavra | Método A | correção (padrão humano + onda) | deslocamento do início |
|---|---|---|---|
| Chove (W006) | 11,080–11,980 | **9,5–10,6** | −1,580 s |
| Chuva (W007) | 11,980–12,880 | **10,8–12,9** | −1,180 s |
| Chove (W008) | 13,300–13,660 | mantido 13,300–13,660 | — |
| Sem (W009) | 13,660–14,120 | mantido 13,660–14,120 | — |

A estrutura repetida sustenta os valores: no primeiro trecho, o “chove” curto de Angelo começa 3,8 s depois do “chove” longo (6,0 − 2,2); no segundo, o “chove” curto do Método A (13,3 s, que já batia no padrão) menos 3,8 s dá 9,5 s. “Chuva” começa 1,3 s depois de “chove” no padrão humano (3,5 − 2,2), logo 10,8 s, com a mesma duração longa de 2,1 s, terminando em 12,9 s, antes do “chove” curto de 13,3 s. W008/W009 foram mantidos porque já batiam no padrão.

## Verificação computacional (forma de onda, sem escuta)

RMS em janelas de 50 ms sobre o clipe local: vale de energia em 9,4–9,5 s (RMS ≈0,071–0,077) seguido de salto forte em ≈9,55 s (RMS 0,179→0,265), compatível com entrada vocal em 9,5 s; energia sustentada alta de 9,6 a 10,3 s e nova subida em 10,7–10,8 s (RMS 0,211→0,270), compatível com “chuva” em 10,8 s; queda em 13,0–13,1 s antes do “chove” curto mantido em 13,3 s. A onda confirma plausibilidade, não prova fonema: instrumento e voz estão misturados, e nenhum ajuste fino além da casa de 0,1 s do padrão humano foi alegado.

## Sílabas recalculadas (derivação proporcional, não medição)

Mesma proporção da correção humana (60/40): **cho** 9,50–10,16 · **ve** 10,16–10,60 · **chu** 10,80–12,06 · **va** 12,06–12,90.

## Limites

- Correção por padrão + onda, rotulada como tal; não é referência humana nem tempo ditado. Angelo continua referência humana parcial (4 de 23 palavras).
- Restante do trecho segue sem validação humana; Método B continua NÃO PRODUZIDO; comparação A×B não realizada; G1/G2/G3 pendentes.
- Histórico preservado: marcações originais do Método A e correção humana anterior não foram apagadas nem reescritas.

## Vídeo refeito

Vídeo local (não publicado neste repositório) com áudio, marcações corrigidas, verde para tempos ditados por Angelo e azul para esta correção por padrão + onda, para nova conferência dele no ouvido.
