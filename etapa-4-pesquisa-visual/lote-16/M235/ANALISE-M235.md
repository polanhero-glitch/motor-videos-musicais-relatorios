# M235 — “Palhaçada” — Slipmami (part. Larinhx) · fan edit de @sasa.03h (Sarah)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 16 (M231–M235).

## Identificação e acesso
- Obra: “Palhaçada” — Slipmami (part. Larinhx). Editor/conta: @sasa.03h (Sarah).
- Fonte direta pública: https://www.instagram.com/reel/DKvJSJlglUk/ (publicado em 2025-06-10; 165.690 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA-ALTA — publicação direta na conta, marca “@sasa.03h | on tiktok” visível no quadro e construção tipográfica integral coerente; sem declaração textual de autoria, por isso não ALTA.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1080x1920, 59.932 fps originais, codec vp9, 16.285 s, 976 frames decodificados, 1407728 bytes, SHA-256 `5fe5f492e0974c5b7d7a2ccdf7f90f18a27b58294e45ec126d5afb7bd3c0b8af`.
- Formato real do conteúdo: Canvas 9:16 (1080×1920) com conteúdo em FAIXA horizontal ~1080×606 (cropdetect 1080:606:0:658 em 13/16 amostras; área ativa medida ~31% da altura a 0,5/2/4/8/12/15 s, linhas ~658–1264). Não é 9:16 nativo de conteúdo: é faixa larga letterbox dentro de canvas vertical, com preto acima e abaixo durante toda a peça.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 16 quadros gerados e inspecionados.
- 4 fps (100%): 65 quadros gerados e inspecionados.
- 8 fps: 0,0–4,0 s, 6,0–10,0 s, 11,0–15,0 s (32 quadros cada); 12 fps: 7,5–9,5 s (24 quadros); crops de detalhe em 8,0 s e 15,0 s.
- Total visual gerado e inspecionado: 203 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 976 frames.
- Medição: diff mediano 0.11, p90 0.35; cortes candidatos 4; grupos diff≥10: 37; áudio RMS mediano 0.2051, silêncio 2.5% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–1,3 s retrato P&B da artista à esquerda da faixa sobre branco; 1,3–16,3 s tipografia condensada extrema alternando escala miúda e gigante que estoura a faixa (“não lembro de ter / PARIDO / mas ela é / MINHA FILHA / não posso usar uma coisa / que ela já me COPIA / eu fui uma mãe ausente / vou ter que pagar pensão / porque essa é MINHA cria”), com inversões preto/branco e palavras cortadas pelas bordas da faixa.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Estouro de escala “PARIDO/FILHA/MINHA” 2,5–4,7 s | palavra miúda centrada | palavra gigante condensada preenche e vaza a faixa | corte para cartão miúdo | ~0,5 s por palavra | salto de escala discreto | faixa + texto | escala extrema com crop pela faixa | média (corte intencional) | alta |
| Inversão preto/branco por palavra | cartão branco | corte para preto com texto branco brilhante | novo cartão | por palavra/frase | corte | faixa + texto | troca de tema por cartão | alta | alta |
| Retrato inicial 0–1,3 s | branco vazio | retrato P&B entra à esquerda | sai para tipografia pura | ~1,3 s | fade/entrada lateral | retrato + faixa | camada fixa em tela | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 7,5–9,5 s mostra saltos discretos de escala e inversões, sem movimento contínuo de câmera; o crop em 8,0 s confirma a palavra cortada pela borda da faixa como efeito de escala, não máscara sobre footage. O retrato inicial é camada fixa; nada acompanha objeto móvel.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: tipografia em faixa com escala extrema e retrato fixo; nenhum elemento adere a footage móvel. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
A escala extrema dentro da faixa cria agressividade gráfica rara; o preço é desperdiçar 69% da altura do canvas — a peça funcionaria igual em 16:9, e é exatamente o caso que o objetivo A manda distinguir de vertical nativo.

## Transferência para o motor
Motor: escala tipográfica extrema com vazamento controlado pelas bordas do quadro; inversão por palavra; faixa como decisão declarada, não disfarce de vertical.

## Fichas ligadas
Análise: [ANALISE-M235](../../lote-16/M235/ANALISE-M235.md) · Estilo: [STYLE-M235-faixa-pb-escala-extrema](../../BIBLIOTECA-DE-ESTILOS/STYLE-M235-faixa-pb-escala-extrema.md) · Técnica: [TECH-M235-escala-extrema-vazamento-faixa](../../BIBLIOTECA-DE-TECNICAS/TECH-M235-escala-extrema-vazamento-faixa.md) · Princípio: [PRINCIPIO-M235-o-grito-e-a-palavra-que-nao-cabe](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M235-o-grito-e-a-palavra-que-nao-cabe.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M230 e os 19 extras (conferência registrada em `../trocas-M231-M235.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
