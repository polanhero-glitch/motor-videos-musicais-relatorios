# V037 — NieR: Automata (game) — @yureiedits9

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO**. Sem duplicar obra/editor do corpus V001–V025/M001–M250/19 extras (grep em `etapa-4-pesquisa-visual/` em 2026-12-14: só ocorrências em listas de descartados do lote 1, nenhuma análise da obra/editor).

## Identificação e acesso
- Obra: fan edit de *NieR: Automata* (personagens 9S, 2B e A2 reconhecíveis; fonte exata — cutscene do jogo ou anime — **indeterminada** nas folhas, não afirmada). **Editor/uploader: @yureiedits9** — legenda é lista genérica de hashtags de anime edit, sem marca visível: **confiança de autoria: MÉDIA-BAIXA para a edição**.
- Fonte direta: https://www.instagram.com/reel/DctlnhLzJkl/ — cópia local baixada sem login (yt-dlp público) em 2026-12-14; publicado em **2026-08-31** (upload_date 20260831, ano conferido). **Status: LOCAL_COMPLETO** (11,33 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 720×1280 (**9:16**), 30 fps, H.264, 339 frames, 3.556.573 bytes, SHA-256 `b7e021b01f54098f314d4a4e92ec43aed1577dd8b5fafaa5b43a8b6beea52a32`.
- **Vertical FORTE (medição):** cropdetect 720:1280:0:0 em **9/9 amostras** 1 fps retornadas — área ativa mediana **100% da altura**. Contato confirma retrato e corpo inteiro enchendo a coluna, sem barras/rotação. Ressalva de duração: 11,3 s, o mais curto da frente.
- Popularidade observada em 2026-12-14 (metadados baixados): **1 curtida, 0 comentários**; visualizações não expostas. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas: contato 1 fps (11), **4 fps 100%** (45), **8 fps em 3 janelas** (0,0–2,0; 3,0–5,0; 6,0–8,0 s — 48) e **12 fps** (1,0–2,2 s, 14; justificativa: cortes secos de 0,433/1,267 s, os dois únicos candidatos). **Total gerado e inspecionado: 120 thumbs** (com 2 crops). Inventário computacional dos 339 frames é medição separada. Sem escuta de áudio.

## Inventário temporal (observado/medido)
- Diff mediano 6,62, p90 30,96; 22 grupos diff ≥ 10 em 11,3 s — corte rápido de retrato. Áudio: RMS mediano 0,162, silêncio 0,9%, 16 onsets (medição, sem escuta).
1. **0–2,5 s — apresentação.** Silhueta contra luz (0 s), 9S de perfil com venda (1 s), 2B de corpo inteiro em pose de combate (2 s).
2. **2,5–5,2 s — ação.** Explosão/energia azul sobre máquina nas escadas (3–4,9 s, 8 fps: raios azuis e fogo), close lateral da 2B (5 s).
3. **5,2–11,33 s — A2 e fecho.** A2 de corpo inteiro e closes alternados (6–9,4 s), silhueta final contra céu claro sobre ruína (10–11,33 s).

## Análise de movimento por evento
- **Alternância de escala (antes/durante/depois):** corpo inteiro (2 s) → ação larga com energia (3,5 s) → close (5 s): cada corte muda a distância, o personagem continua sendo o eixo vertical.
- **Energia como preenchimento:** os raios azuis (3,6–4,2 s, 8 fps) ocupam a largura e justificam a coluna cheia mesmo sem personagem no centro.
- **Tracking:** não demonstrado; cortes secos sobre footage, sem elemento aderido mensurável.

## Técnica/visual
- Luz dourada de ruína, saturação alta (média 45,3%), azul elétrico como acento.
- Retrato de personagem é a rota que enche 9:16 sem letterbox em game/anime.

## Leitura humanizada
Cartão de visita de 11 s: apresenta três personagens sem contar nada — e funciona como pôster animado. Defeitos: curto demais para arco; legenda spam de hashtags; autoria fraca.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V037-alternar-escala-personagem](../../principios/PRINCIPIO-V037-alternar-escala-personagem.md). Style: [STYLE-V037-retrato-personagem-game](../../estilos/STYLE-V037-retrato-personagem-game.md). Técnica: [TECH-V037-corte-retrato-corpo-inteiro](../../tecnicas/TECH-V037-corte-retrato-corpo-inteiro.md). Ideia original: lyric-retrato com personagem original do motor alternando corpo inteiro/close/ação, energia colorida preenchendo a coluna — sem personagens/arte desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional de game). **Vertical 9:16: FORTE** (100% medido), duração curta declarada. Limitações: sem escuta; fonte exata indeterminada; autoria média-baixa.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted — log (ended=true, posição final 11,329 s, 11 amostras); player `player-passagem-integral-V037.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V037/`. Inspeção: contato 11 + 4 fps 45 + 8 fps 48 + 12 fps 14 + 2 crops = 120 thumbs.
