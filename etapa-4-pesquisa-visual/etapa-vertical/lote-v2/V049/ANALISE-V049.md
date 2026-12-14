# V049 — modular synth // audio-reactive visualizer de Mattia Cupelli (@mattiacupelli_) — split hardware/neblina (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente E, lote vertical 2 do motor de vídeos musicais; linguagem: visualizer experimental em split, distinta da linha generativa de quadro cheio de V022. Sem duplicar corpus/extras (grep em 2026-12-14, sem ocorrências para mattiacupelli_/DWbZ0e3iBlz).

## Identificação e acesso
- Obra: peça experimental sem título, legenda "modular_synth // audio-reactiv_visualizer #experimentalmusic #touchdesigner". **Editor/uploader: MATTIA CUPELLI (@mattiacupelli_)**. **Confiança de autoria: ALTA** (primeira pessoa, ferramenta declarada); sincronismo fino áudio↔visual **não alegado** sem escuta.
- Fonte direta: https://www.instagram.com/reel/DWbZ0e3iBlz/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-03-28. **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 720×1280 (**9:16**), 30 fps, H.264, 674 frames, 22,51 s, SHA-256 `8b07118cf3cc20730e323c41675e3d81cf041ebd4d5ceaf1ca28cf6b45c331a4`.
- **Vertical (medição): FORTE** — altura ativa 100% nas 22 amostras, cropdetect (escala 360) `360:640:0:0` em 20. Split horizontal concebido para a coluna: modular com cabos no terço superior, floresta de neblina com linhas geométricas nos dois terços inferiores, flashes atravessando a divisão. Não é letterbox nem crop.
- Popularidade observada em 2026-12-14: 3 curtidas, 2 comentários nos metadados baixados (visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (22), **4 fps 100%** (90), **8 fps em 3 janelas** (0,5–2,5 s; 7,5–9,5 s; 15,0–17,0 s — 48) e **12 fps** (0,7–2,2 s, 18). **Total: 180 thumbs** (+ capturas e 2 crops). Sem escuta.

## Inventário temporal (observado/medido)
- Diff mediano 2,29, p90 5,35; cortes candidatos em 0,97, 8,10, 15,27 e 22,40 s (fecho) e 13 grupos diff ≥ 10 — flashes brancos são os saltos principais. Áudio (medição): RMS mediano 0,117, silêncio 0,0%, 0 onsets pelo limiar.
1. **0–5 s — floresta de troncos.** Neblina, chão claro texturizado e pontos de luz entre troncos; linhas finas ligam o modular à cena.
2. **5–8 s — silhueta e teia.** Figura escura surge na neblina cercada por teia de linhas geométricas.
3. **8–12 s — clarão e coluna de luz.** Flash branco atravessa o split e a cena vira cânion escuro com coluna de luz/neblina.
4. **12–22,5 s — neblina pulsante.** A coluna de luz respira e estoura em branco em pulsos, com o modular recebendo os mesmos flashes no topo.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Flash inicial | 0,00 s modular escuro | 0,97 s corte/flash branco | 2,00 s floresta de troncos |
| Virada para cânion | 7,00 s teia de linhas | 8,10 s flash atravessa o split | 9,00 s coluna de luz no escuro |
| Pulso final | 20,00 s neblina densa | 21,00 s estouro branco | 22,51 s fim no clarão |

## Refinamento 8/12 fps + crops
8 fps 0,5–2,5 s mostra o flash inicial; 7,5–9,5 s isola a virada floresta→cânion com o topo também estourando; 15,0–17,0 s mostra o pulso da coluna. **12 fps 0,7–2,2 s** detalha o primeiro clarão quadro a quadro. Crops 4,0 s (troncos/linhas) e 12,0 s (coluna de neblina).

## Tracking / composição
Sem tracking: composição em duas faixas screen-space com linhas de ligação desenhadas entre elas; visual generativo embaixo, hardware filmado em cima. TouchDesigner declarado; patch e mapeamento áudio→visual exatos indeterminados sem escuta.

## Leitura humanizada
Causa e efeito na mesma coluna: vê-se a máquina e o mundo que ela gera. Gancho no contraste modular colorido × neblina monocromática. Defeitos: flashes brancos repetidos podem cansar e a cena inferior é abstrata a ponto de não ter leitura narrativa.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V049-causa-em-cima-efeito-embaixo](../../principios/PRINCIPIO-V049-causa-em-cima-efeito-embaixo.md). Style: [STYLE-V049-modular-neblina-split](../../estilos/STYLE-V049-modular-neblina-split.md). Técnica: [TECH-V049-split-hardware-visualizer](../../tecnicas/TECH-V049-split-hardware-visualizer.md). Ideia original: split vertical fonte-do-som/visual gerado com linhas de ligação e flashes compartilhados, sem copiar obra ou conta. O motor precisa de: duas faixas sincronizadas, overlay de linhas e pulso de exposição comum.

## Veredito
**ANALISADA_COMPLETA** (visualizer experimental em split, vertical FORTE).

## Registro da passagem integral
Chrome/Xvfb (:96, 8996), muted — `log-reproducao-integral-V049.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V049/capturas-passagem-integral-V049.jpg`. Inspeção: 22 + 90 + 48 + 18 + 2 = 180 thumbs.
