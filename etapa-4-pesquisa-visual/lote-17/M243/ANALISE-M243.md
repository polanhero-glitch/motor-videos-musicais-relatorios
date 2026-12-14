# M243 — “Eternamente” — Gal Costa · fan edit de zTheuu

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 17 (M241–M245).

## Identificação e acesso
- Obra: “Eternamente” — Gal Costa. Editor/conta: zTheuu.
- Fonte direta pública: https://www.youtube.com/watch?v=RDFYAn9s1G8 (publicado em 2026-04-09; 152 visualizações e 24 curtidas nos metadados públicos baixados).
- Autoria graduada: ALTA — publicação direta no canal do editor e descrição declara o processo (“Musica - Eternamente | Gal Costa / Anime - One Piece / Software - Alight Motion / Celular - A16 Samsung”), evidência pública de autoria e ferramenta.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 960x720, 18.0 fps originais, codec h264, 40.667 s, 732 frames decodificados, 6614596 bytes, SHA-256 `85623879399191e70d5d9e8ccfae413bb25a04fb843cfd91cbc6e353bc672fc7`.
- Formato real do conteúdo: 4:3 cheio (960×720; área ativa 100% da altura e da largura até ~34 s; preto integral de ~34–40,7 s é cauda vazia, declarada) — não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb, ended=true); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 41 quadros gerados e inspecionados.
- 4 fps (100%): 163 quadros gerados e inspecionados.
- 8 fps: 5,0–9,0 s, 17,0–21,0 s, 27,0–31,0 s (32 quadros cada); 12 fps: 8,0–10,0 s (24 quadros); crops de detalhe em 7,50 s e 28,50 s.
- Total visual gerado e inspecionado: 326 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 732 frames.
- Medição: diff mediano 6.81, p90 21.45; cortes candidatos 3; grupos diff≥10: 39; áudio RMS mediano 0.0586, silêncio 17.2% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–5 s desktop antigo (céu, grama, ícones) com janela abrindo; 5–12 s janela de programa com mangá/anime dentro e placa “SOMOS MESMO O TEMPO” (leitura do quadro: “SOMESMO / O TEMPO”), página virando no canto inferior direito e revelando rosto; 12–19 s paisagem de anime com personagem ao fundo e recortes de rosto nas bordas, mão gigante entra; 19–22 s janela de editor de imagem (Paint) com arte de One Piece; 22–26 s personagem em chamas com “PASSARÁ” gigante atrás do corpo; 27–29 s preto com “INSEGUÍVEIS” em branco recortado com personagens dentro das letras; 29–34 s “SENSAÇÕES” sobre silhuetas caindo em feixes de luz; 34–40,7 s preto.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Desktop → janela → placa 5,0–12,0 s | desktop vazio | janela escala/abre, placa tipográfica assenta embaixo, página vira no canto revelando rosto | composição em camadas de UI | ~7,0 s | escala + page-curl | desktop + janela + placa + curl | camadas 2D com máscara de página (page-curl); não é tracking | média (placa parcialmente ocluída) | alta |
| “PASSARÁ” atrás do corpo 22,0–26,0 s | chamas | palavra gigante atrás do personagem, chamas à frente | palavra ocluída pelo corpo | ~4,0 s | permanência com footage de anime em movimento | palavra + personagem + chamas | oclusão por z-order/máscara sobre footage animado; palavra fixa em screen-space | média | alta |
| “INSEGUÍVEIS” recortado 27,0–29,0 s | preto | letras brancas com personagens dentro do desenho da letra | palavra-objeto completa | ~2,0 s | reveal/escala | fundo + palavra recortada | máscara tipográfica (letra como janela) | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 8,0–10,0 s mostra a página virando progressivamente no canto (curl com máscara) enquanto janela e placa permanecem fixas em screen-space: a oclusão é da máscara do curl, não aderência a footage. Em 22–26 s a palavra fica fixa e o personagem/chamas se movem à frente — oclusão, não tracking.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real demonstrado: há máscara tipográfica, page-curl, oclusão por z-order sobre footage de anime e camadas de UI fixas. Nenhum elemento adere a objeto móvel de filmagem; método de máscara não é declarado além do software (Alight Motion, na descrição). Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
MPB × anime com desktop como palco: a letra mora em placa, atrás do corpo e dentro da própria letra. A cauda preta de ~6 s e os 18 fps originais são limites declarados.

## Transferência para o motor
Motor: desktop/UI como cenário com janelas em camadas; palavra atrás do corpo com oclusão; letra como janela (máscara tipográfica) com imagem dentro.

## Fichas ligadas
Análise: [ANALISE-M243](../../lote-17/M243/ANALISE-M243.md) · Estilo: [STYLE-M243-desktop-antigo-anime-placa](../../BIBLIOTECA-DE-ESTILOS/STYLE-M243-desktop-antigo-anime-placa.md) · Técnica: [TECH-M243-mascara-tipografica-page-curl-ui](../../BIBLIOTECA-DE-TECNICAS/TECH-M243-mascara-tipografica-page-curl-ui.md) · Princípio: [PRINCIPIO-M243-a-letra-muda-de-suporte](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M243-a-letra-muda-de-suporte.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M240 e os 19 extras (conferência registrada em `../trocas-M241-M245.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
