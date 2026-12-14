# V046 — primeira animação mixed media de Yana (@yana_collage_art) — colagem sobre praia girada (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente E (V046–V050), lote vertical 2 do motor de vídeos musicais; linguagem: colagem/mixed media, distinta das de V021–V025. Sem duplicar obra/editor do corpus M001–M250, V001–V025 nem dos 19 extras (grep em 2026-12-14 nos `ANALISE-*.md`, sem ocorrências para yana_collage_art/DRM4rJ6DX5A).

## Identificação e acesso
- Obra: peça de colagem sem título de música creditado na legenda ("My first mixed media animation", cerca de 6 horas de produção declaradas). **Editora/uploader: Yana (@yana_collage_art)**. **Confiança de autoria: ALTA para a animação/colagem** (legenda em primeira pessoa); **BAIXA para a obra musical**, não nomeada.
- Fonte direta: https://www.instagram.com/reel/DRM4rJ6DX5A/ — cópia local baixada sem login em 2026-12-14; publicado em 2025-11-18 (metadados, ano conferido). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 360×640 (**9:16**), 30 fps, H.264, 389 frames, 12,98 s, SHA-256 `c5a8b1a61201370c48f8e365423691cc94a693899cb165d039e98d47984d5773`.
- **Vertical (medição): FORTE com ressalva de orientação** — altura ativa 100% nas 13 amostras a 1 fps, cropdetect (escala 360) `360:640:0:0` em 11. A cena é rodada 90°: a faixa de pedras ocupa a lateral esquerda de cima a baixo, o mar turquesa vira parede e o corpo atravessa a coluna deitado; rabiscos, fios e contornos usam topo/meio/base. Não é letterbox nem crop, mas a leitura exige girar a cabeça — ressalva declarada, sem inflar.
- Popularidade observada em 2026-12-14: 23 curtidas, 6 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (13), **4 fps 100%** (52), **8 fps em 3 janelas** (0,2–2,2 s; 4,0–6,0 s; 9,5–11,5 s — 48) e **12 fps** (1,0–2,5 s, 18). **Total: 133 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 0,08, p90 25,33; 2 cortes candidatos (1,27; 4,27 s) e 31 grupos diff ≥ 10 — base fotográfica quase parada com camadas desenhadas mudando em saltos. Áudio (medição): RMS mediano 0,178, silêncio 0,0%, 2 onsets.
1. **0–4,3 s — retrato e caderno.** Rosto deitado (quadro girado), batom vermelho, rabiscos azuis/vermelhos sobre a foto, caderno segurado; tinta verde cobre o rosto e letras surgem no fundo.
2. **4,3–6,5 s — praia girada.** Pedras à esquerda, mar turquesa à direita, figura de blusa lilás deitada atravessando a coluna; ondas concêntricas desenhadas ao redor dela.
3. **6,5–9,5 s — fios e gemas.** Fios roxos e esferas coloridas se multiplicam e se cruzam sobre a água; a figura encolhe no afastamento.
4. **9,5–13,0 s — mão, pé e sol.** Close de mão e pé com contorno luminoso sobre as ondas desenhadas; mão alcança um sol de papel no fecho.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Tinta cobre o rosto | 1,17 s rosto visível | 1,33 s mancha verde sobre o rosto | 2,42 s mancha domina o terço superior |
| Entrada da praia | 4,00 s retrato com rabisco roxo | 4,27 s corte para pedras/mar | 5,00 s figura lilás na coluna |
| Sol de papel | 11,00 s pé com contorno | 12,00 s mão e sol branco | 12,98 s fim sobre o mar |

## Refinamento 8/12 fps + crops
8 fps 0,2–2,2 s mostra os rabiscos nascendo sobre a foto; 4,0–6,0 s isola o corte retrato→praia e as ondas concêntricas; 9,5–11,5 s detalha mão/pé com contorno. **12 fps 1,0–2,5 s**: a mancha verde avança quadro a quadro sobre o rosto enquanto o caderno permanece — animação de camada, não de câmera. Crops 7,0 s (fios/gemas sobre a água) e 10,0 s (mão com contorno).

## Tracking / composição
Sem tracking fotográfico demonstrado: foto-base parada em screen-space com camadas desenhadas (tinta, rabisco, fio, contorno) animadas por cima; z-order foto < desenho < figura recortada. Método exato indeterminado a partir dos quadros.

## Leitura humanizada
Diário visual de praia em que o desenho invade a foto: primeiro o rosto é riscado, depois o mar inteiro vira página. Gancho na cor turquesa e no estranhamento da orientação girada. Defeitos: 360×640 de baixa resolução, música sem crédito e leitura girada que pode afastar quem não gira o celular.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V046-girar-o-mundo-na-coluna](../../principios/PRINCIPIO-V046-girar-o-mundo-na-coluna.md). Style: [STYLE-V046-colagem-praia-girada-turquesa](../../estilos/STYLE-V046-colagem-praia-girada-turquesa.md). Técnica: [TECH-V046-rabisco-sobre-foto-e-fios](../../tecnicas/TECH-V046-rabisco-sobre-foto-e-fios.md). Ideia original: foto de paisagem rodada 90° como página vertical, com desenho que cresce sobre ela verso a verso, sem copiar obra ou conta. O motor precisa de: camadas de rabisco com crescimento animado, recorte de figura e contorno luminoso ancorado.

## Veredito
**ANALISADA_COMPLETA** (colagem/mixed media, vertical FORTE com ressalva de orientação).

## Registro da passagem integral
Chrome/Xvfb (:96, 8996), muted — `log-reproducao-integral-V046.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V046/capturas-passagem-integral-V046.jpg`. Inspeção: 13 + 52 + 48 + 18 + 2 = 133 thumbs.
