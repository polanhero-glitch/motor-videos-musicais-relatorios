# V035 — Tuyo ao vivo (indie, palco e plateia)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO**. Sem duplicar obra/editor de V001–V025, M001–M250 nem dos 19 extras (grep em títulos/análises em 2026-12-14, sem ocorrências da obra/editor).

## Identificação e acesso
- **Artista/uploader: TUYO (@oituyo, conta oficial)** — legenda cita o verso “mesmo sendo tão pequena n fico mais assustadaaa”. **Confiança de autoria: ALTA para publicação oficial**.
- Fonte direta: https://www.instagram.com/reel/DE98Pe-xg_b/ — cópia local baixada sem login em 2026-12-14; publicado em 2025-01-18 (ano conferido nos metadados). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 720×1280 (**9:16**), 30 fps, H.264, 2020 frames, duração 67,33 s, SHA-256 `bc0e94bdd608da9e90270082f1bed01f8f48e8347d79337bd326effe76225e76`.
- **Vertical (medição):** altura ativa mediana 87% (mín. 41% em quadros escuros, máx. 100%), ativo mediano 59,6%, cropdetect 360:640:0:0 em 27/67 amostras. **FORTE com ressalva**: cones de luz no topo, palco no meio e plateia em silhueta na base usam a altura, mas a base escura reduz a área ativa medida. Não é letterbox: a silhueta é conteúdo.
- Popularidade observada em 2026-12-14: 3.745 curtidas, 143 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (67), **4 fps 100%** (269), **8 fps em 3 janelas** (20,0–22,0 s; 39,5–41,5 s; 58,5–60,5 s — 48) e **12 fps** (40,2–41,7 s, 18). **Total: 404 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 2,46, p90 11,78; 5 cortes candidatos (40,70; 48,00; 50,10; 52,67; 59,73 s), 58 grupos diff ≥ 10. Áudio (medição): RMS mediano 0,133, silêncio 0,0%, 71 onsets.
1. **0–17 s — cantora sob cones.** Luz magenta/azul descendo do topo, cantora de saia longa no centro, letra miúda e cabeças da plateia na base.
2. **17–28 s — duo no palco.** Segunda voz e teclado entram, gesto amplo e troca de cor para âmbar/magenta.
3. **28–47 s — plano aberto.** Banda inteira pequena sob feixes brancos/coloridos, plateia em silhueta ocupando o terço inferior.
4. **47–67,3 s — cores e fecho.** Alternância azul/magenta, cantoras se aproximam no centro e a luz fecha em magenta.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Duo entra | 16,00 s cantora sozinha | 17,00 s segunda voz/teclado | 20,00 s duo sob cones |
| Plano aberto | 27,00 s meio plano | 28,00 s banda inteira | 30,00 s plateia em silhueta |

## Refinamento 8/12 fps + crops
8 fps 20–22 s (duo), 39,5–41,5 s (feixe branco) e 58,5–60,5 s (magenta); 12 fps 40,2–41,7 s detalha a troca de luz. Crops 12,0 s (cantora e cones) e 54,0 s (palco aberto e plateia).

## Tracking / composição
Sem tracking fotográfico demonstrado: composição em screen-space/plano de câmera, sem alegação de ancoragem a objeto móvel. Método exato de produção indeterminado a partir dos quadros.

## Leitura humanizada
Indie ao vivo em três faixas: luz, palco e plateia. Gancho é o cone magenta sobre a cantora; defeitos: letra miúda, performers pequenos no plano aberto e base muito escura.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V035-plateia-silhueta-moldura](../../principios/PRINCIPIO-V035-plateia-silhueta-moldura.md). Style: [STYLE-V035-indie-palco-cones-luz-plateia](../../estilos/STYLE-V035-indie-palco-cones-luz-plateia.md). Técnica: [TECH-V035-cones-luz-letra-miuda](../../tecnicas/TECH-V035-cones-luz-letra-miuda.md). Ideia original: palco vertical em três faixas com cones de luz como capítulos e plateia-silhueta como base. O motor precisa de: feixes coloridos, silhuetas e letra miúda sobre palco.

## Veredito
**ANALISADA_COMPLETA** (vertical conforme medição acima, sem inflar). Limitações: sem escuta; sincronismo fino e tracking não alegados.

## Registro da passagem integral
Chrome/Xvfb, muted — `log-reproducao-integral-V035.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V035/capturas-passagem-integral-V035.jpg`. Inspeção: 67 + 269 + 48 + 18 + 2 = 404 thumbs.
