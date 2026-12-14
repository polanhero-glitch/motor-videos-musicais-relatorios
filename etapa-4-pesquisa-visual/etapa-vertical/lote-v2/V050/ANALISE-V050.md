# V050 — "Blue" (Jackson Wang) por Sam Kenneally (@sam_kenneally) — animação frame a frame em linha azul (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente E, lote vertical 2 do motor de vídeos musicais; linguagem: animação 2D desenhada frame a frame, distinta da dança flat de V023. Sem duplicar corpus/extras (grep em 2026-12-14, sem ocorrências para sam_kenneally/Jackson Wang/DJECA9ux_XN).

## Identificação e acesso
- Obra: visualizer animado para "Blue", de Jackson Wang, creditado na legenda ("my longest frame by frame animation yet"). **Editor/uploader: Sam Kenneally (@sam_kenneally)**. **Confiança de autoria: ALTA para a animação**; obra musical de terceiro, creditada.
- Fonte direta: https://www.instagram.com/reel/DJECA9ux_XN/ — cópia local baixada sem login em 2026-12-14; publicado em 2025-04-30. **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 360×640 (**9:16**), 30 fps, H.264, 2001 frames, 66,71 s (acima dos 60 s preferidos, abaixo do teto de 90 s), SHA-256 `c343b37fc01b92746a86ba7b8bf8efe52820f5d4cdd194ae6ac0303f3cb12a6f`.
- **Vertical (medição): FORTE com ressalva** — altura ativa 100% nas 67 amostras, cropdetect (escala 360) `360:640:0:0` em 65; ressalva honesta: fundo branco/azul infla a área ativa e vários quadros têm desenho esparso no centro com vazio acima/abaixo (quarto, lata, fotos). Outros usam a coluna de verdade: silhuetas em corpo inteiro, rosto refletido metade/metade e painéis triplos empilhados. Não é letterbox nem crop.
- Popularidade observada em 2026-12-14: 20 curtidas, 8 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (67), **4 fps 100%** (267), **8 fps em 3 janelas** (4,0–6,0 s; 19,0–21,0 s; 44,0–46,0 s — 48) e **12 fps** (32,2–33,7 s, 18). **Total: 402 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 0,16, p90 2,72; 11 cortes candidatos (4,37; 6,63; 13,73; 19,47; 23,47; 25,47; 32,50; 44,57; 46,57; 58,63; 66,63 s) e 31 grupos diff ≥ 10 — desenho lento com inversões branco↔azul. Áudio (medição): RMS mediano 0,140, silêncio 0,6%, 3 onsets.
1. **0–13,7 s — quarto e objetos.** Cama desenhada, silhuetas azuis de casal de mãos dadas, lata virada derramando, fotos rasgadas flutuando.
2. **13,7–25,5 s — azul saturado.** Asa de avião sobre nuvens, boneco de neve, manchas brancas granuladas e rabiscos em campo azul.
3. **25,5–38 s — rosto refletido e janela.** Rosto deitado com reflexo espelhado na metade inferior, plantas na janela, sol/luz pulsante com raios.
4. **38–58,6 s — painéis triplos e casal.** Grade de 3 painéis empilhados (olho com lágrima, gato, disco) alternando com silhuetas dançando e luz pulsante.
5. **58,6–66,7 s — mancha final.** Campo azul granuloso com formas brancas orgânicas até o fim.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Silhuetas surgem | 3,00 s elipse esparsa | 4,37 s corte para casal azul | 6,00 s campo azul cheio |
| Luz pulsante | 32,00 s plantas na janela | 32,50 s corte para sol com raios | 34,00 s halo girando |
| Painéis triplos | 38,00 s silhueta azul | 39,00 s grade olho/gato/disco | 44,57 s corte para rabiscos |

## Refinamento 8/12 fps + crops
8 fps 4,0–6,0 s mostra a entrada das silhuetas; 19,0–21,0 s isola as manchas granuladas; 44,0–46,0 s mostra a saída dos painéis para rabiscos. **12 fps 32,2–33,7 s**: corte seco das plantas para o sol pulsante, que cresce e encolhe quadro a quadro. Crops 20,0 s (mancha granulada) e 40,0 s (painéis triplos).

## Tracking / composição
Sem tracking: desenho em screen-space com inversões de fundo, reflexo espelhado e grade de painéis dividindo a altura. Frame a frame declarado na legenda; taxa de desenho exata indeterminada a partir dos quadros.

## Leitura humanizada
Melancolia em linha azul: pouco traço, muito papel e o azul tomando a coluna nos refrões visuais. Gancho nas silhuetas e nos painéis empilhados. Defeitos: 66,7 s com trechos esparsos demais, baixa resolução (360×640) e repetição dos painéis.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V050-desenho-esparso-que-respira](../../principios/PRINCIPIO-V050-desenho-esparso-que-respira.md). Style: [STYLE-V050-linha-azul-papel](../../estilos/STYLE-V050-linha-azul-papel.md). Técnica: [TECH-V050-frame-a-frame-paineis-empilhados](../../tecnicas/TECH-V050-frame-a-frame-paineis-empilhados.md). Ideia original: linha monocromática sobre papel com inversões de fundo e painéis empilhados na coluna, sem copiar obra ou conta. O motor precisa de: traço com textura de papel, reflexo espelhado e grade vertical de painéis.

## Veredito
**ANALISADA_COMPLETA** (animação 2D frame a frame, vertical FORTE com ressalva do desenho esparso; duração acima da preferida registrada).

## Registro da passagem integral
Chrome/Xvfb (:96, 8996), muted — `log-reproducao-integral-V050.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V050/capturas-passagem-integral-V050.jpg`. Inspeção: 67 + 267 + 48 + 18 + 2 = 402 thumbs.
