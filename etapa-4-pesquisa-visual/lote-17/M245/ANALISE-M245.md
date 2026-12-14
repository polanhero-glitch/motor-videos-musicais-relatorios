# M245 — “Me Desculpa Jay Z” — Baco Exu do Blues · fan edit de 777 tpg (@777.edits.gg)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 17 (M241–M245).

## Identificação e acesso
- Obra: “Me Desculpa Jay Z” — Baco Exu do Blues. Editor/conta: 777 tpg (@777.edits.gg).
- Fonte direta pública: https://www.youtube.com/watch?v=dBPhBWJIG54 (publicado em 2023-09-17; 133 visualizações e 6 curtidas nos metadados públicos baixados).
- Autoria graduada: ALTA — publicação direta no canal do editor, descrição declara contatos do editor (Instagram @777.edits.gg) e a assinatura “@777.edits.gg” aparece no quadro; a música usada é creditada com link na descrição.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1920x1080, 60.0 fps originais, codec h264, 34.667 s, 2080 frames decodificados, 17706870 bytes, SHA-256 `5bde3e71b9678a8cdbeb21011c8a8eb953c8a53b7c43bc58a9ae96473fca9cc7`.
- Formato real do conteúdo: 16:9 cheio (1920×1080; área ativa 100% nas amostras de 10,4 s, 17,3 s e 31,2 s; abertura preta 0–4 s declarada) — não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb, ended=true); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 35 quadros gerados e inspecionados.
- 4 fps (100%): 139 quadros gerados e inspecionados.
- 8 fps: 4,0–8,0 s, 9,0–13,0 s, 28,0–32,0 s (32 quadros cada); 12 fps: 10,0–12,0 s (24 quadros); crops de detalhe em 5,50 s e 29,50 s.
- Total visual gerado e inspecionado: 296 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 2080 frames.
- Medição: diff mediano 3.44, p90 39.5; cortes candidatos 7; grupos diff≥10: 46; áudio RMS mediano 0.3372, silêncio 5.5% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–4 s preto; 4–7 s “eu, não gosto de você” em branco/vermelho com escala elástica; 7–9 s “não quero mais” roxo desfocado em profundidade; 9–11,5 s “POR FAVOR, NÃO ME LIGUE MAIS” manuscrita sobre papel com telefone preto gigante, zoom até a letra sair do quadro; 11,5–14 s “eu amo tanto você” miúda em túnel roxo; 14–19 s “SORRIO AO TE VER” com seta desenhada e mãos negras com “mas não esqueça eu jamais” em diagonal; 19–23 s retorno de “eu, não gosto de você” e “SORRIO AO TE VER”; 23–28 s “não quero não te ver jamais” girando e “EU PAREÇO COM VOCÊ” sobre partículas/mãos; 28–31 s “NO ESPELHO ESTÁ VOCÊ” entre duas mãos; 31–34,7 s padrão zebra com “NÃO ME ENLOUQUEÇA MAIS” e corte para preto.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Zoom “POR FAVOR, NÃO ME LIGUE MAIS” 10,0–11,6 s | frase assentada sobre papel/telefone | câmera virtual aproxima até a letra estourar o quadro, com blur de movimento | túnel roxo com frase miúda | ~1,6 s | zoom-in acelerado | papel + telefone + texto | escala keyframed do conjunto; não é tracking | alta | alta |
| “eu, não gosto de você” elástico 4,0–7,0 s e retorno 19,0–21,0 s | preto/branco | bloco tipográfico entra com escala e assentamento elástico, “não” em vermelho | bloco assentado | ~3,0 s | escala com overshoot | fundo + texto | keyframe de escala em screen-space | alta | alta |
| “NO ESPELHO ESTÁ VOCÊ” entre mãos 28,0–31,0 s | mãos se aproximando | frase fixa no centro, mãos emolduram por cima/baixo | frase emoldurada | ~3,0 s | permanência | footage de mãos + texto | texto fixo em screen-space sobre footage; sem aderência às mãos | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 10,0–12,0 s mostra o zoom contínuo do conjunto papel+telefone+texto com blur crescente até o corte para o túnel: escala keyframed, sem elemento ancorado a objeto. Em 28–31 s as mãos se movem e a frase permanece fixa — screen-space, não tracking.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: zoom de conjunto, escala elástica e texto fixo sobre footage de mãos. Nenhuma aderência a objeto móvel demonstrada. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
Rap tipográfico de contrastes: bloco elástico, manuscrito sobre papel, túnel, zebra. Cada trecho troca fundo e registro; a abertura preta de 4 s é o único desperdício.

## Transferência para o motor
Motor: zoom até a letra estourar o quadro como transição; bloco com overshoot elástico e palavra destacada em cor; padrão gráfico (zebra) como fundo de trecho.

## Fichas ligadas
Análise: [ANALISE-M245](../../lote-17/M245/ANALISE-M245.md) · Estilo: [STYLE-M245-preto-vermelho-zebra-manuscrito](../../BIBLIOTECA-DE-ESTILOS/STYLE-M245-preto-vermelho-zebra-manuscrito.md) · Técnica: [TECH-M245-zoom-estoura-quadro-transicao](../../BIBLIOTECA-DE-TECNICAS/TECH-M245-zoom-estoura-quadro-transicao.md) · Princípio: [PRINCIPIO-M245-o-zoom-como-pontuacao](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M245-o-zoom-como-pontuacao.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M240 e os 19 extras (conferência registrada em `../trocas-M241-M245.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
