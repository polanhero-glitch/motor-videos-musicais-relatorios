# V016 — "Move Over" (Janis Joplin) — reel oficial da conta da artista (starburst e repetição tipográfica)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente D (V016–V020), etapa extra vertical do motor de vídeos musicais. Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos das análises antes de fechar a escolha).

## Identificação e acesso
- Obra: trecho de "Move Over", de Janis Joplin (álbum *Pearl*, 1971; versos exibidos "make up your mind, honey/darling, you're playing with me… either be my loving man, I said let me, honey, let me be" conferem com a letra oficial).
- Editor/uploader: conta oficial Janis Joplin no Instagram; autor da peça não creditado na legenda — **confiança de autoria: MÉDIA-ALTA para origem oficial (conta da artista + chamada ao álbum *Pearl*); BAIXA para o animador individual, não nomeado**.
- Fonte direta: https://www.instagram.com/reel/DdB5Pq7kf-W/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-09-08 (data dos metadados baixados, ano conferido). **Status: LOCAL_COMPLETO** (25,515 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920, 30 fps, VP9, 765 frames, SHA-256 `d7d20be6efa777e26519dbc1255ae9bcfb94c02f59f805badcae4335ccedf2a6`.
- **Verificação vertical — FORTE:** área ativa a 1 fps: altura ativa mediana 100% (mínimo 0% só em amostra inicial/final escura), cropdetect predominante 1080:1920:0:0. A tipografia ocupa topo, meio e base em todas as cenas: starburst de altura inteira, faixas verticais azul/vermelha lado a lado, anel de texto centrado com microtexto até as bordas e pilha final descendo a coluna. Não é crop nem letterbox.
- Popularidade observada em 2026-12-14: 721 curtidas, 2 comentários (metadados públicos baixados; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (26), **4 fps 100%** em folhas de 8 s (102), **8 fps em 3 janelas** (0.8–2.0 s (10); 11.8–13.0 s (10); 18.2–19.4 s (10)) e **12 fps em microevento** (8.8–9.8 s (12)), mais 2 crops de detalhe. **Total gerado e inspecionado: 172 thumbs** (contagem do manifesto de amostragem). Inventário computacional dos 765 frames é medição separada — amostragem visual não é "frame a frame". Sem escuta de áudio: envelope/onsets são medição computacional (RMS mediano 0.1187, silêncio 0.0%, 5 onsets pelo limiar); sincronismo fino não alegado.

## Inventário temporal (observado/medido)
Diff mediano 6.83, p90 11.02; cortes candidatos em 1.467, 12.467, 16.967, 18.833 s.
1. **0–1,9 s** "OH" gigante dentro de starburst lilás/vinho/azul; a explosão cresce, inverte cores (azul a 0,75 s, vinho a 1,05–1,3 s) e "YEAH." surge pequeno no centro e cresce (1,43–1,68 s, janela 8 fps). Gancho imediato.
2. **2,0–5,2 s** duas faixas verticais (azul à esquerda, vermelha à direita): "MAKE UP" entra deslizando na faixa azul, "YOUR MIND." sobe na vermelha, "HONEY" atravessa a fronteira entre as faixas (4,0–4,75 s) — a coluna é dividida em dois trilhos de leitura.
3. **5,25–8,9 s** disco vinho de microtexto circular ("hey-hey you're playing with me…") girando; "YOU'RE PLAYING WITH ME" em anel cresce do centro (6,0–8,75 s) com "HEY- HEY- HEY" miúdo no miolo.
4. **9,0–12,4 s** parede azul de repetições "MAKE UP YOUR MIND, DARLING" como textura; a frase protagonista entra palavra a palavra em branco/lilás por cima (9,05–11,0 s, 12 fps), deslizando lateralmente com motion blur.
5. **12,47–16,0 s** bordas onduladas vermelhas/rosas varrem a tela (12,43–12,8 s, 8 fps) e revelam "YOU'RE PLAYING WITH ME." e depois "COME ON NOW" em lilás sobre vinho, com sombra deslocada.
6. **16,0–18,8 s** starburst volta: anéis concêntricos expandem (16,0–16,5 s) e "NOW EITHER BE MY LOVING MAN" empilha dentro da explosão, linha a linha (16,75–18,5 s).
7. **18,83–25,5 s** transição em blocos/fatias horizontais (18,82–19,2 s, 8 fps) para fundo vinho com repetição "I SAID LET ME HONEY"; a pilha rosa "I SAID / LET ME / HONEY, / LET ME / BE, / YEAH" desce a coluna inteira enquanto a câmera virtual desce junto (19,25–24,0 s); fade final.

## Eventos antes/durante/depois
| Janela | Antes | Durante | Depois |
|---|---|---|---|
| 0,75–1,68 s | starburst azul sem texto | inversão para vinho | "YEAH." cresce no centro |
| 3,75–4,75 s | "MAKE UP"/"YOUR MIND." nos trilhos | "HONEY" desliza da esquerda | palavra assentada cruzando a fronteira azul/vermelha |
| 8,8–9,7 s | anel "YOU'RE PLAYING WITH ME" | fatias da parede azul invadem (12 fps) | frase protagonista entra sobre a textura |
| 12,3–12,93 s | parede azul completa | bordas onduladas varrem | nova cena vinho revelada |
| 18,7–19,32 s | starburst com a frase completa | fatiamento horizontal | pilha final sobre repetição |

## Refinamento 8/12 fps + crops
8 fps: nascimento do "YEAH." por escala dentro da explosão (0,8–2,0 s); varredura ondulada como wipe com borda viva (11,8–13,0 s); fatiamento em tiras na troca de cena (18,2–19,4 s). 12 fps (8,8–9,8 s, microevento justificado: a troca anel→parede acontece em <0,3 s): a parede azul entra em fatias horizontais alternadas sobre o disco. Crops (5,0 e 21,0 s): fonte display condensada com cortes internos (o "I" e o "L" têm fenda), repetição de fundo em tom sobre tom sem contorno — textura é a própria letra.

## Tracking e construção espacial
Sem footage fotográfico: nada a rastrear. Tudo é screen-space 2D com z-order (textura de repetição atrás, frase protagonista na frente, starburst como máscara de cena); parallax não demonstrado; método de produção indeterminado a partir do arquivo.

## Leitura humanizada
Sensação de cartaz psicodélico que grita: cada frase é um pôster que se monta na frente do olho. Gancho nos primeiros 0,5 s ("OH" ocupando a tela). Momento memorável: a pilha final descendo a coluna sobre a própria repetição (21–23 s) — a altura vira escada de leitura. Defeitos: legibilidade do microtexto circular é decorativa (não se lê); o fade final é abrupto; paleta satura e cansa em loop.

## Transferência para o motor de vídeos musicais (sem copiar obra/personagem/asset)
um sistema de "frase-textura + frase-protagonista": o motor gera a parede de repetições da frase em tom sobre tom e monta a frase legível por cima palavra a palavra, com máscaras de explosão/anel próprias e trilhos verticais de leitura — sem copiar starburst, paleta ou fonte desta peça.
- Style: [STYLE-V016-starburst-repeticao-psicodelica](../../estilos/STYLE-V016-starburst-repeticao-psicodelica.md)
- Técnica: [TECH-V016-starburst-repeticao-psicodelica](../../tecnicas/TECH-V016-starburst-repeticao-psicodelica.md)
- Princípio: [PRINCIPIO-V016-starburst-repeticao-psicodelica](../../principios/PRINCIPIO-V016-starburst-repeticao-psicodelica.md)

## Veredito
**ANALISADA_COMPLETA**. **Vertical 9:16 de verdade: SIM, FORTE** (medição acima). Limitações: sem escuta; autoria individual conforme a confiança declarada.
