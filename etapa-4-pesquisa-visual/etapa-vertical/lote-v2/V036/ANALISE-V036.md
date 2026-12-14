# V036 — Lookism (manhwa) — @gun_edits0

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO**. Sem duplicar obra/editor do corpus V001–V025/M001–M250/19 extras (grep em `etapa-4-pesquisa-visual/` em 2026-12-14: só ocorrências em listas de descartados do lote 1, nenhuma análise da obra/editor).

## Identificação e acesso
- Obra: fan edit do manhwa *Lookism* (Park Tae-joon/PTJ; "PTJ COMICS" legível no moletom, 0–4,8 s). **Editor/uploader: @gun_edits0** (conta temática do personagem Gun) — sem marca de editor visível nos frames e sem legenda nos metadados: **confiança de autoria: MÉDIA para a edição**; painéis sem licença.
- Fonte direta: https://www.instagram.com/reel/DWd_xzqiVLK/ — cópia local baixada sem login (yt-dlp público) em 2026-12-14; publicado em **2026-03-29** (upload_date 20260329, ano conferido). **Status: LOCAL_COMPLETO** (24,03 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 718 frames, 4.413.680 bytes, SHA-256 `553ec4b4f81e293f8e2f123b40b34c960986acd2af2672c4370de06252edf39c`.
- **Vertical FORTE (medição):** cropdetect 1080:1920:0:0 em **22/22 amostras** 1 fps — área ativa mediana e mínima **100% da altura**. Contato visual confirma: balão no topo, corpo inteiro e close enchendo a coluna, sem barras, sem rotação, sem canvas. Último ~1,5 s é fade para preto (22–24 s), não letterbox.
- Popularidade observada em 2026-12-14 (metadados baixados): **2.031 curtidas, 10 comentários**; visualizações não expostas. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas: contato 1 fps (24), **4 fps 100%** (96), **8 fps em 3 janelas** (4,5–6,5; 11,5–13,5; 16,0–18,0 s — 48) e **12 fps** (14,0–15,2 s, 14; justificativa: o único corte seco detectado, 14,167 s, para o painel WHACK). **Total gerado e inspecionado: 184 thumbs** (+ 2 crops incluídos na contagem do manifesto). Inventário computacional dos 718 frames é medição separada. Sem escuta de áudio.

## Inventário temporal (observado/medido)
- Diff mediano 2,85, p90 10,79; 1 corte candidato (14,167 s), 10 grupos diff ≥ 10 — ritmo de painéis com pan/crossfade, não de ação animada. Áudio: RMS mediano 0,134, silêncio 2,5%, 13 onsets (medição, sem escuta).
1. **0–4,8 s — balão-âncora.** "...LITTLE DANIEL, RIGHT?" no topo; Daniel de costas (moletom PTJ) ao lado de personagem feminina de frente. Painel quase parado com leve aproximação.
2. **4,8–11,9 s — corpo inteiro.** Figura de capuz em pé ocupando a coluna (5–7 s, rosto apagado pela luz), costas inclinadas diante de multidão (7,5–9,5 s), capuz sendo ajustado em fundo escuro com névoa (10–11,9 s).
3. **11,9–16,3 s — luta em painel.** Corpos invertidos em queda (12–14 s); corte seco em 14,167 s para onomatopeias "WHACK/THWACK" com figuras em movimento desenhado (14–16 s).
4. **16,3–24,03 s — close e trio.** Crossfade (8 fps, 16,0–16,4 s) para close de Daniel com a legenda do painel "...THAT MAN'S DESTRUCTION TECHNIQUE!" na base (16,4–18,5 s); trio de pé enchendo a coluna (18,6–21,9 s); fade para preto (22–24,03 s).

## Análise de movimento por evento
- **Crossfade entre painéis (antes/durante/depois):** antes, painel WHACK (16,0 s); durante, o close nasce por cima em ~0,4 s (16,0–16,38 s, 8 fps); depois, close limpo com legenda na base (16,5 s). É dissolução, não corte — o balão/legenda funciona como âncora enquanto a imagem troca.
- **Balão e legenda como moldura:** topo (balão) e base (legenda) seguram a leitura vertical; o miolo é o personagem.
- **Tracking:** ausente; arte estática, movimento é pan/crossfade. Parallax não demonstrado.

## Técnica/visual
- Sépia quente uniforme sobre painéis coloridos — grade que unifica capítulos diferentes.
- Vertical nativa da fonte: página de webtoon já é coluna; corpo inteiro cabe sem crop.

## Leitura humanizada
Edit de aura: pouco acontece, mas cada painel é um pôster. Momento memorável: o close com a legenda na base (16,5 s). Defeitos: abertura parada demais (0–4,8 s quase sem movimento), fade final longo e rosto apagado em 5–7 s.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V036-balao-ancora](../../principios/PRINCIPIO-V036-balao-ancora.md). Style: [STYLE-V036-sepia-manhwa-luta](../../estilos/STYLE-V036-sepia-manhwa-luta.md). Técnica: [TECH-V036-crossfade-painel-balao](../../tecnicas/TECH-V036-crossfade-painel-balao.md). Ideia original: lyric como pôster de luta desenhado pelo motor — balão no topo com a pergunta da letra, legenda na base com a resposta, crossfade entre quadros originais — sem personagens/arte desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional de manhwa). **Vertical 9:16: FORTE** (100% medido). Limitações: sem escuta; autoria média (sem marca/legenda).

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted — log (ended=true, posição final 24,033 s, 24 amostras); player `player-passagem-integral-V036.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V036/`. Inspeção: contato 24 + 4 fps 96 + 8 fps 48 + 12 fps 14 + 2 crops = 184 thumbs.
