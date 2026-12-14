# V040 — Violet Evergarden (anime) — @bluiru (remake de @prowerrr)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO**. Sem duplicar obra/editor do corpus V001–V025/M001–M250/19 extras (grep em `etapa-4-pesquisa-visual/` em 2026-12-14: só ocorrências em listas de descartados do lote 1, nenhuma análise da obra/editor).

## Identificação e acesso
- Obra: fan edit do anime *Violet Evergarden*, **remake declarado** do edit 9:16 de @prowerrr (legenda: "started this 5 years ago n finally finished; remake of @prowerrr's 9:16 edit"). **Editor/uploader: @bluiru (shai)** — **confiança de autoria: ALTA para o remake/edição**; o conceito original é creditado a @prowerrr pelo próprio editor. Footage sem licença.
- Fonte direta: https://www.instagram.com/reel/DWYhIVGEak0/ — cópia local baixada sem login (yt-dlp público) em 2026-12-14; publicado em **2026-03-27** (upload_date 20260327, ano conferido). **Status: LOCAL_COMPLETO** (26,03 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 720×1280 (**9:16**), 24 fps, H.264, 624 frames, 8.319.921 bytes, SHA-256 `727198c5df72a7dfd4b44dbe66a9af8fb2e20526717aefc297bc4e2a0fc0fa0f`.
- **Vertical FORTE (medição):** cropdetect 720:1280:0:0 em **24/24 amostras** 1 fps — área ativa mediana e mínima **100% da altura**. É o caso mais explícito da frente: o formato é o tema (cartões "9:16" em 0–1,6 s e 23–26 s) e a composição é design editorial concebido para a coluna, não crop de horizontal.
- Popularidade observada em 2026-12-14 (metadados baixados): **76 curtidas, 13 comentários**; visualizações não expostas. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas: contato 1 fps (26), **4 fps 100%** (104), **8 fps em 3 janelas** (2,0–4,0; 6,0–8,0; 14,0–16,0 s — 48) e **12 fps** (1,4–2,6 s, 14; justificativa: corte de 1,625 s do cartão de loading para o pôster FLOWER). **Total gerado e inspecionado: 194 thumbs** (com 2 crops). Inventário computacional dos 624 frames é medição separada. Sem escuta de áudio.

## Inventário temporal (observado/medido)
- Diff mediano 10,2, p90 48,06; 54 grupos diff ≥ 10 — o edit mais movimentado da frente. Áudio: RMS mediano 0,130, silêncio 0,8%, 33 onsets (medição, sem escuta; sincronismo fino não alegado).
1. **0–5,3 s — manifesto do formato.** Silhueta com "LOADING" e "9:16" (0–1,6 s); pôster "FLOWER" com kanji gigante (1,9–2,7 s); Violet à beira do lago com círculos de paleta e códigos hex (3–4,9 s); título diagonal "VIOLET EVERGARDEN THE AUTO MEMOIR DOLL" (5 s).
2. **5,3–11,2 s — cena 1.** Close espelhado do rosto (6–7 s), olho azul com o número "1" (8 s), quarto de hospital com Violet no chão (9–10 s), cartão azul "2" (11 s).
3. **11,2–17,2 s — cenas 2 e 3.** Círculos gráficos sobre desfoque (12 s), objeto sobre mesa (13 s), cartão "3" sobre guarda-chuva (14 s), Violet correndo sobre a água (15 s), parede de quadros/fotos (16 s), cartão "4" (17 s).
4. **17,2–26,03 s — cena 4 e assinatura.** Cena quente à luz de vela (18 s), mar e céu (19 s), closes com "END SEQUENCE" e waveform desenhada (20–22 s), cartão final "9:16 / REMAKE @PROWERRR" (23–26,03 s).

## Análise de movimento por evento
- **Cenas numeradas (antes/durante/depois):** cartão com número (8 s "1", 11 s "2", 14 s "3", 17 s "4") anuncia, a cena roda, o próximo cartão troca o capítulo — estrutura de design editorial, não de AMV contínuo.
- **Paleta como gráfico:** círculos com códigos hex sobre a cena do lago (3–4,9 s) transformam cor em informação visual dentro da coluna.
- **Tracking:** não demonstrado; gráficos são overlays de design, sem adesão mensurável a footage móvel.

## Técnica/visual
- Design editorial sobre anime: pôster, paleta hex, título diagonal, cartões numerados, waveform de fecho.
- 24 fps e cortes frequentes (diff mediano 10,2) — ritmo de motion design, não de slideshow.

## Leitura humanizada
O formato como assinatura: o edit se apresenta como objeto 9:16 antes de mostrar a personagem. É o mais desenhado da frente e o que mais ensina ao motor. Defeito: referências internas (remake de um edit de 2018) exigem contexto; sem ele, os cartões numerados parecem arbitrários.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V040-formato-como-assinatura](../../principios/PRINCIPIO-V040-formato-como-assinatura.md). Style: [STYLE-V040-design-editorial-anime](../../estilos/STYLE-V040-design-editorial-anime.md). Técnica: [TECH-V040-cenas-numeradas-paleta](../../tecnicas/TECH-V040-cenas-numeradas-paleta.md). Ideia original: lyric editorial vertical com cenas numeradas, paleta da própria cena como gráfico e cartão de formato na abertura/fecho, tudo com material original do motor — sem personagens/arte desta obra e sem copiar o layout do remake.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional de anime, remake declarado). **Vertical 9:16: FORTE** (100% medido; formato como tema). Limitações: sem escuta; conceito original de @prowerrr creditado.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted — log (ended=true, posição final 26,03 s, 26 amostras); player `player-passagem-integral-V040.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V040/`. Inspeção: contato 26 + 4 fps 104 + 8 fps 48 + 12 fps 14 + 2 crops = 194 thumbs.
