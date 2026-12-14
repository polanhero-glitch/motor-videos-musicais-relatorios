# M242 — “Esperar Pra Ver” — Evinha · fan edit de @halftaciturn (taci)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 17 (M241–M245).

## Identificação e acesso
- Obra: “Esperar Pra Ver” — Evinha. Editor/conta: @halftaciturn (taci).
- Fonte direta pública: https://www.instagram.com/reel/DG01NfGOoFj/ (publicado em 2025-03-05; 6.917 curtidas nos metadados públicos baixados; visualizações não expostas).
- Autoria graduada: MÉDIA-ALTA — publicação direta na conta do editor, legenda “qual a próxima música eu faço edit? comenta aí” com #editlyrics/#evangelionfont e construção tipográfica integral coerente; a obra foi identificada pela letra no quadro (“no domingo eu li sua carta imensa…”, “Esperar Pra Ver”, Evinha), pois a legenda não declara a música — registrado como identificação por letra, não por metadado. Sem declaração textual “editado por mim”, por isso não ALTA.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 720x1280, 30.0 fps originais, codec h264, 15.333 s, 460 frames decodificados, 940191 bytes, SHA-256 `194a92733c51be1bf6e5bc347148729191b3596b319a79ecd5a7ba10cbf99925`.
- Formato real do conteúdo: canvas 9:16 nativo (720×1280), mas conteúdo concentrado na metade superior: área ativa medida de 29% da altura a 1,5 s, ~50–51% a 4,6–7,7 s e 17% a 10,8–13,9 s — vertical nativo de canvas e de composição (nasce vertical, sem faixa nem letterbox), porém NÃO é vertical forte de altura inteira; declarado sem inflar.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb, ended=true); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 15 quadros gerados e inspecionados.
- 4 fps (100%): 61 quadros gerados e inspecionados.
- 8 fps: 0,0–4,0 s, 4,0–8,0 s, 9,0–13,0 s (32 quadros cada); 12 fps: 4,0–6,0 s (24 quadros); crops de detalhe em 2,50 s e 7,50 s.
- Total visual gerado e inspecionado: 198 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 460 frames.
- Medição: diff mediano 0.18, p90 2.45; cortes candidatos 2; grupos diff≥10: 4; áudio RMS mediano 0.1147, silêncio 1.3% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–3,8 s preto integral, frase empilha linha a linha à esquerda (“no / domingo / eu li sua / carta / imensa”, última palavra deslocada à direita); 4,0–8,7 s estrelas brancas fixas nos cantos e palavra única trocando no centro (“contando → tudo → a → primeira → vez → o que → pensa”); 8,7–10,2 s “SOUBE / DE” em serifada condensada à esquerda; 10,2–15,4 s frase miúda centrada (“e fiquei como quem não vive no mundo…”) até o fim.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Empilhamento “no domingo eu li sua carta imensa” 0,0–3,8 s | preto vazio | linhas entram uma a uma, alinhadas à esquerda, “imensa” deslocada | bloco tipográfico completo | ~3,8 s | reveal por linha, seco | fundo + texto | reveal discreto em screen-space | alta | alta |
| Palavra única entre estrelas 4,0–8,7 s | estrelas fixas | palavra troca por corte/fade curto no mesmo lugar (“contando/tudo/a/primeira…”) | sequência completa | ~4,7 s | troca seca com fade breve | fundo + estrelas fixas + palavra | camada fixa + troca de texto; estrelas não se movem | alta | alta |
| Esvaziamento final 10,2 s | “SOUBE DE” grande | corte para frase miúda centrada | frase sozinha por ~5,2 s | corte | — | fundo + texto | corte + permanência | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 4,0–6,0 s mostra a troca “contando → tudo” com crossfade de poucos quadros e as estrelas absolutamente fixas: não há parallax nem tracking, é troca de texto em camada fixa. O empilhamento inicial é reveal por linha sem movimento de câmera.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: não há footage; há tipografia em screen-space sobre preto, estrelas como camada fixa e reveal discreto. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
Vertical MPB minimalista: a altura é usada como respiro (texto na metade superior, preto embaixo), não como prateleira cheia — funciona como pausa, mas não prova vertical forte. A força está no ritmo palavra a palavra e na troca de registro (sans → serifada condensada → miúda).

## Transferência para o motor
Motor: empilhamento por linha com deslocamento da última palavra; palavra única entre ornamentos fixos; esvaziamento para frase miúda como parâmetro de cena vertical.

## Fichas ligadas
Análise: [ANALISE-M242](../../lote-17/M242/ANALISE-M242.md) · Estilo: [STYLE-M242-preto-estrelas-palavra-unica](../../BIBLIOTECA-DE-ESTILOS/STYLE-M242-preto-estrelas-palavra-unica.md) · Técnica: [TECH-M242-reveal-linha-palavra-unica-vertical](../../BIBLIOTECA-DE-TECNICAS/TECH-M242-reveal-linha-palavra-unica-vertical.md) · Princípio: [PRINCIPIO-M242-o-preto-como-silencio](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M242-o-preto-como-silencio.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M240 e os 19 extras (conferência registrada em `../trocas-M241-M245.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
