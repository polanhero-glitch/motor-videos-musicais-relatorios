# V039 — Sweet Home (manhwa de horror) — @orewaakito

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO**. Sem duplicar obra/editor do corpus V001–V025/M001–M250/19 extras (grep em `etapa-4-pesquisa-visual/` em 2026-12-14: só ocorrências em listas de descartados do lote 1, nenhuma análise da obra/editor).

## Identificação e acesso
- Obra: fan edit do manhwa *Sweet Home* (Kim Carnby/Hwang Young-chan; legenda indica Hyun nos capítulos finais). **Editor/uploader: @orewaakito** — legenda própria com hashtags da obra, sem marca visível nos frames: **confiança de autoria: MÉDIA para a edição**; painéis sem licença.
- Fonte direta: https://www.instagram.com/reel/DOIbnMNkvok/ — cópia local baixada sem login (yt-dlp público) em 2026-12-14; publicado em **2025-09-03** (upload_date 20250903, ano conferido). **Status: LOCAL_COMPLETO** (16,77 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 360×640 (**9:16**, baixa resolução), 30 fps, H.264, 500 frames, 769.281 bytes, SHA-256 `af7c2eace14501bde2d1167c2b3bc8182db4f0cb047c26dac7f410c8cd3870c7`.
- **Vertical FORTE (medição):** cropdetect 360:640:0:0 em **14 amostras** e 360:638 em 1 — área ativa mediana **100% da altura**. Contato confirma painéis e onomatopeias enchendo a coluna sobre fundo escuro integrado, sem barras de canvas nem rotação. Ressalva: 360×640 é o arquivo mais fraco da frente em resolução.
- Popularidade observada em 2026-12-14 (metadados baixados): **48 curtidas, 15 comentários**; visualizações não expostas. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas: contato 1 fps (17), **4 fps 100%** (67), **8 fps em 3 janelas** (0,0–2,0; 6,5–8,5; 12,0–14,0 s — 48) e **12 fps** (4,5–5,7 s, 14; justificativa: corte candidato de 4,8 s). **Total gerado e inspecionado: 148 thumbs** (com 2 crops). Inventário computacional dos 500 frames é medição separada. Sem escuta de áudio.

## Inventário temporal (observado/medido)
- Diff mediano 0,07, p90 18,69; 24 grupos diff ≥ 10 — painéis parados com trocas frequentes. Áudio: RMS mediano 0,153, silêncio 0,0%, 13 onsets (medição, sem escuta).
1. **0–5,9 s — confronto.** Balões "DUN", "JISU...", "URGH." e onomatopeia "WHISH" sobre closes e luta em painel (0–5 s); figura ajoelhada com arma (4 s).
2. **5,9–11,4 s — a pergunta.** Luta com onomatopeias grandes (6–7 s), balão "DO YOU THINK I'M HUMAN?" sobre o rosto transformado (8 s), corpo inteiro monstruoso com lâmina (9 s), reações de medo (10–11 s).
3. **11,4–16,77 s — monstro e fecho.** Garra e impacto (12–14 s), criatura de quatro patas sob chuva de onomatopeias (15 s), balão escuro "HOME..." e olho brilhante (16–16,77 s).

## Análise de movimento por evento
- **Onomatopeia como quadro (antes/durante/depois):** antes, close (3 s); durante, "WHISH" ocupa a base e vira o elemento gráfico principal; depois, o painel seguinte já nasce com nova onomatopeia. A letra desenhada faz o papel de efeito de movimento.
- **Pergunta no balão como clímax:** "DO YOU THINK I'M HUMAN?" (8 s) é o centro emocional e está no topo da coluna.
- **Tracking:** ausente; painéis estáticos com trocas secas.

## Técnica/visual
- Paleta roxo/marrom dessaturada, luma médio baixo (61,1) — horror por escuridão.
- Baixa resolução (360×640) amacia o traço; defeito do arquivo, não da composição.

## Leitura humanizada
Horror de painel: a pergunta no balão vale o edit inteiro. Defeitos: resolução baixa, trocas rápidas demais para ler balões pequenos, escuridão que esconde detalhe.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V039-pergunta-no-balao](../../principios/PRINCIPIO-V039-pergunta-no-balao.md). Style: [STYLE-V039-horror-painel-onomatopeia](../../estilos/STYLE-V039-horror-painel-onomatopeia.md). Técnica: [TECH-V039-onomatopeia-como-quadro](../../tecnicas/TECH-V039-onomatopeia-como-quadro.md). Ideia original: lyric de horror com quadros originais escuros, onomatopeia desenhada como efeito e uma pergunta central no balão — sem personagens/arte desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional de manhwa). **Vertical 9:16: FORTE** (100% medido), baixa resolução declarada. Limitações: sem escuta; autoria média.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted — log (ended=true, posição final 16,765 s, 17 amostras); player `player-passagem-integral-V039.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V039/`. Inspeção: contato 17 + 4 fps 67 + 8 fps 48 + 12 fps 14 + 2 crops = 148 thumbs.
