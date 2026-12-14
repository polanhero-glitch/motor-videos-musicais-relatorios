# M229 — "Greater Than One" (Ericdoa) × *Bocchi the Rock!* — rudy kun (painéis que viram página)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — fan edit internacional AMV (20,9 s) de painéis, página de nota de dólar e tipografia miúda integrada. Sem duplicar obra/editor do corpus M001–M220/extras (conferido por grep no staging).

## Identificação e acesso
- Obra: AMV de "Greater Than One", de Ericdoa, sobre *Bocchi the Rock!* (descrição declara música, anime e versos exibidos: "SOMEONE WHO CAN GUIDE ME / I CAN'T DO NO / LIL BAG / CASH OUT / SHOTS COMIN' IN / USED TO BE LUCKY / THREE MEALS / 1ST PLACE"). **Editor/uploader: rudy kun** (@rud1kun) — descrição declara After Effects CC 2020, loja de project files e redes — **confiança de autoria: ALTA para a edição (conta + software + projeto); anime e faixa de terceiros**.
- Fonte direta: https://www.youtube.com/watch?v=bRU8u_NYLys — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2023-05-05 (timestamp da plataforma). **Status: LOCAL_COMPLETO** (20,914 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização; anime e faixa protegidos. Download não é licença.
- Arquivo: 1600×1080 (**~1,48:1 cheio, conteúdo preenchendo o quadro** — cropdetect 1600×1080 em 40/40 quadros amostrados; entre 4:3 e 16:9, **não é 9:16**), 23,976 fps, AV1+Opus, 501 frames, SHA-256 `de5fac27b9c360a28588b4895ae3417ea47098fe01aea0eea0b2459e3756ef4c`.
- Popularidade observada em 2026-12-14: 151.614 visualizações, 9.216 curtidas (metadados públicos). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON abaixo) + folhas com timestamp visível: contato 1 fps (21 quadros), **4 fps cobrindo 100%** em 4 folhas de até 6 s (84 quadros), **8 fps em 3 janelas** (2,5–5,0 s; 5,5–8,0 s; 10,0–12,5 s — 60 quadros) e **12 fps em microevento** (6,0–7,5 s, 18 quadros; justificativa: a página da nota de dólar vira sobre a cena em <1,5 s). FPS original 23,976; intervalos 1 s / 0,25 s / 0,125 s / ≈0,083 s. **Total gerado e inspecionado: 183 thumbs** (+ capturas). Inventário computacional dos 501 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 4,78 com p90 38,26; 28 grupos diff ≥ 10 em 21 s (~1,3/s) e 2 cortes candidatos no limiar alto (87,08; em 3,25 s, 5,30 s). Áudio: RMS mediano 0,114, silêncio 4,3%, 25 onsets pelo limiar adotado, sem escuta — sincronismo fino é hipótese.
1. **0–3,25 s — player parado.** Cena de livraria dentro de player de música com assinatura "RUDY" na parede e barra de progresso avançando (0,00–3,00 s); clareia e sai. Abertura **estática longa** para um edit de 21 s — defeito registrado, embora a assinatura dentro da cena seja elegante.
2. **3,25–5,0 s — neon no asfalto (8 fps).** Faixa de pedestres com "someone who can guide me" em script neon vermelho projetado no chão, câmera avançando sobre o texto (3,50–4,25 s) — tipografia ancorada ao plano do chão com perspectiva, evidência multi-quadro de aderência ao plano enquanto a câmera se move.
3. **5,0–6,0 s — rosto e etiqueta.** Personagem em close com "I can't do no" e versão chibi com "Lil bag" em etiqueta azul (5,00–5,50 s), blur de chicote.
4. **6,0–7,75 s — página de dólar (8 fps + 12 fps).** Personagem com guitarra à esquerda e nota de 100 dólares gigante à direita cuja página **vira** revelando desenho de perfil no medalhão (6,00–7,50 s); "cash out" miúdo sobre a mão. **Refinamento 8/12 fps:** não é corte entre planos — é uma folha que gira em 3D sobre a cena, com a borda curvando e ocluiindo a personagem durante a virada (6,25–7,00 s).
5. **7,75–10,25 s — painéis de palco.** Janelas arredondadas empilhadas com guitarra e palco, "shots comin' in" e "both knees" miúdos nos cantos (7,75–9,00 s); latas/pílulas sobre texto gigante desfocado (9,50–10,00 s).
6. **10,25–14,25 s — quarto, cerejeiras e troféu (8 fps).** Painel inclinado com "been eating" (10,25–10,75 s), personagem dançando no quarto com "Used to be lucky" (11,25–11,75 s), grupo sob cerejeiras com "three meals" (12,25–12,50 s) e rosto atrás de "RUN IT UP" com "1st place" em etiqueta (13,25–14,00 s).
7. **14,25–20,91 s — vazio e logo.** Fundo claro com frase miúda "could care about what he feel" (14,25–15,25 s) e logo animado mínimo até o fim (~5,6 s de cauda). Fecho **longo demais**.

## Análise de movimento por evento
- **Neon no chão (3,50–4,25 s):** texto em perspectiva sobre o asfalto mantendo aderência ao plano enquanto a câmera avança — o caso mais próximo de tracking/planar do lote, mas é composição sobre plano desenhado/filmado parado, declarado como ancoragem planar, não tracking de footage móvel.
- **Página que vira (6,00–7,50 s):** rotação 3D de folha com curvatura de borda, oclusão temporária da cena; camadas: cena / folha / desenho do medalhão. Easing suave com assentamento (confiança média a 12 fps).
- **Painéis (7,75–11,75 s):** janelas arredondadas que deslizam/empilham com tipografia miúda nos cantos — legibilidade baixa de propósito, função de textura.
- **Etiquetas (5,50 s, 13,25 s):** palavra em adesivo azul sobre a personagem — assinatura visual repetida.

## Técnica/visual
- **Rosa pastel + azul** como sistema; painéis arredondados e folha de papel como suportes.
- **Tipografia miúda integrada** em vez de palavra gigante: a letra é detalhe de cena.
- **Assinatura dentro da cena** (parede da livraria) em vez de logo sobreposto.

## Leitura humanizada
Sensação de caderno de recortes animado: cada verso é uma página que vira. Momento memorável: a nota de dólar virando página (6,50 s). Defeitos: abertura estática de 3,25 s e cauda de logo de ~5,6 s somam quase metade da duração útil.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M229-a-pagina-que-vira](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M229-a-pagina-que-vira.md). Style: [STYLE-M229-rosa-painel-papel](../../BIBLIOTECA-DE-ESTILOS/STYLE-M229-rosa-painel-papel.md). Técnica: [TECH-M229-folha-3d-sobre-cena](../../BIBLIOTECA-DE-TECNICAS/TECH-M229-folha-3d-sobre-cena.md). Ideia original: num edit MPB vertical, folha desenhada pelo motor vira sobre a cena revelando o verso seguinte, com letra miúda ancorada ao chão/parede em perspectiva, sem imagens/fontes desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional AMV/painéis). Limitações: ~1,48:1 declarado (não 9:16); sem escuta; abertura/cauda longas.

## Registro da passagem integral
Reprodução visual real em janela do Chrome sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek — detalhes no log bruto `log-reproducao-integral-M229.json`; player: `player-passagem-integral-M229.html`; capturas: `evidencias/M229/capturas-passagem-integral-M229.jpg`. Inspeção visual ampliada: contato 1 fps (21), folhas 4 fps integrais (84), janelas 8 fps 2,5–5,0/5,5–8,0/10,0–12,5 s (60), micro 12 fps 6,0–7,5 s (18) — 183 thumbs inspecionados em `~/workspace/motor-validacao/etapa-4-lote15/evidencias/M229/`.
