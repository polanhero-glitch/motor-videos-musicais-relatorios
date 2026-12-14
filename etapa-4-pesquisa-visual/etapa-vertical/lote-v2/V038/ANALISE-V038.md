# V038 — Wind Breaker (manhwa de ciclismo) — @_windbreakerx

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO**. Sem duplicar obra/editor do corpus V001–V025/M001–M250/19 extras (grep em `etapa-4-pesquisa-visual/` em 2026-12-14: só ocorrências em listas de descartados do lote 1, nenhuma análise da obra/editor).

## Identificação e acesso
- Obra: fan edit do manhwa *Wind Breaker* (Yongseok Jo, creditado na legenda; capítulo 546, conversa entre Vinny Hong e Jay Jo). **Editor/uploader: @_windbreakerx** — legenda "Hope you like my new edit", marca "_windbreakerx" nos painéis e pedido de não repostar: **confiança de autoria: MÉDIA-ALTA para a edição**; painéis sem licença.
- Fonte direta: https://www.instagram.com/reel/DJMck_do7pI/ — cópia local baixada sem login (yt-dlp público) em 2026-12-14; publicado em **2025-05-03** (upload_date 20250503, ano conferido). **Status: LOCAL_COMPLETO** (16,0 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 480 frames, 4.651.653 bytes, SHA-256 `ccd3c1b1b530358c325830a72a94a4154eaa839e4947aebceb3169effb52163f`.
- **Vertical FORTE (medição):** cropdetect 1080:1920:0:0 em **14/14 amostras** 1 fps — área ativa mediana e mínima **100% da altura**. Contato confirma painéis enchendo a coluna, sem barras/rotação. É esporte pela obra (ciclismo), mas o trecho é conversa pós-corrida: nenhuma bicicleta em movimento.
- Popularidade observada em 2026-12-14 (metadados baixados): **10.208 curtidas, 6 comentários**; visualizações não expostas. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas: contato 1 fps (16), **4 fps 100%** (64), **8 fps em 3 janelas** (0,0–2,0; 6,0–8,0; 12,0–14,0 s — 48) e **12 fps** (1,8–3,0 s, 14; justificativa: a troca de painel de 1,967 s, para medir se há crossfade ou corte seco). **Total gerado e inspecionado: 144 thumbs** (com 2 crops). Inventário computacional dos 480 frames é medição separada. Sem escuta de áudio.

## Inventário temporal (observado/medido)
- Diff mediano **0,01** — painéis parados de ~2 s; 14 grupos diff ≥ 10 são as trocas. Áudio: RMS mediano 0,139, silêncio 0,0%, 24 onsets (medição, sem escuta; sincronismo fino não alegado).
1. **0–6 s — os dois.** Vinny de cabelo prateado sorrindo (0–2 s), Vinny de cabelo vermelho com garrafa ao lado de Jay (2–4 s), os dois sentados no chão com a bicicleta caída entre eles (4–6 s).
2. **6–12 s — closes de esforço.** Jay de perfil suando diante da multidão (6–8 s), close do rosto de Jay (8–10 s), Vinny de frente com bandagens no rosto (10–12 s).
3. **12–16 s — fecho.** Pernas e público em plano baixo (12–14 s), Jay de costas com hoodie (14–15,77 s), fade final.

## Análise de movimento por evento
- **Slideshow de painel (antes/durante/depois):** painel parado ~2 s, troca seca/curta (1,967 s, 12 fps), novo painel parado. Quem se move é só a montagem — não há pan mensurável dentro do painel (diff mediano 0,01).
- **Suor/bandagem como narrativa:** o esforço está no desenho (gotas, bandagens, bicicleta no chão), não em animação.
- **Tracking:** ausente.

## Técnica/visual
- Painéis coloridos limpos, sem grade aparente; marca d'água pequena no painel.
- A coluna cheia vem da página vertical do webtoon, não de crop.

## Leitura humanizada
Pausa depois da corrida: dois rivais exaustos conversando em painéis parados. Funciona pelo desenho e pela ordem dos closes. Defeito: é slideshow — sem a música (não ouvida) e sem conhecer a obra, o movimento é quase zero.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V038-pausa-pos-esforco](../../principios/PRINCIPIO-V038-pausa-pos-esforco.md). Style: [STYLE-V038-painel-parado-conversa](../../estilos/STYLE-V038-painel-parado-conversa.md). Técnica: [TECH-V038-slideshow-painel-2s](../../tecnicas/TECH-V038-slideshow-painel-2s.md). Ideia original: lyric de pausa pós-esforço com quadros originais parados de ~2 s, closes alternados de dois personagens e objeto caído no chão como centro — sem personagens/arte desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional de manhwa/esporte). **Vertical 9:16: FORTE** (100% medido). Limitações: sem escuta; movimento mínimo declarado (slideshow).

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted — log (ended=true, posição final 16,0 s, 16 amostras); player `player-passagem-integral-V038.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V038/`. Inspeção: contato 16 + 4 fps 64 + 8 fps 48 + 12 fps 14 + 2 crops = 144 thumbs.
