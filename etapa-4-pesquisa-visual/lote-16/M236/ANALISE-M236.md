# M236 — "Dracula" (Tame Impala) — bakhorr (tipografia 3D em túnel, vertical 9:16 nativo)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — mograph/kinetic typography vertical (16,1 s) em que a frase é um objeto 3D brilhante que gira, tomba e é atravessado pela câmera num vazio preto. Sem duplicar obra/editor do corpus M001–M230/extras (grep no staging).

## Identificação e acesso
- Obra: fan edit de "Dracula", de Tame Impala (hashtags da legenda declaram #dracula #tameimpala; versos exibidos: "The morning light is turning blue / I feel the feeling is bizarre / The night is almost over / I still don't know where you are / The shadows yeah, they keep on changing / Pretty like a movie star / Daylight makes me feel like Dracula"). **Editor/uploader: Bakhor Ashimov (@bakhorr)** — legenda declara "still got the mograph skills / Done in After effects" — **confiança de autoria: ALTA para a edição (conta do editor + software declarado); faixa de terceiro sem licença**.
- Fonte direta: https://www.instagram.com/reel/DZXR1Y8IEyi/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-06-09 (timestamp da plataforma, ano conferido). **Status: LOCAL_COMPLETO** (16,137 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização. Download não é licença.
- Arquivo: 1080×1920 (**9:16 vertical nativo de conteúdo**), 30 fps, VP9, 484 frames, SHA-256 `bf479ace7f595ab9001d6d407d9223f59f5ade089daa3fb10d6bc243d95064d9`.
- **Vertical (medição):** sem barras fixas — a área ativa (pixels >28 de luma, escala 180 px) varia por momento: y 0,29–0,71 (0,5 s), 0,28–0,87 (3 s), 0,25–0,72 (6 s), 0,17–0,83 (9 s), 0,12–0,76 (12 s), 0,23–0,87 (14,5 s); x chega às bordas (0,00–0,99) em vários momentos. O preto é fundo da cena, não letterbox: a frase tomba na diagonal usando a altura (3 s, 6 s, 11 s, 13–15 s) e sai do quadro pelas laterais. Uso da altura: parcial a forte — repousos centrados, travessias diagonais ocupam 60–75% da altura. Distinção: **nativo** (não é crop de horizontal nem faixa com legenda; a composição nasce vertical).
- Popularidade observada em 2026-12-14: 97.381 curtidas, 376 comentários (metadados públicos; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON) + folhas com timestamp: contato 1 fps (16), **4 fps 100%** em folhas de 6 s (65), **8 fps em 3 janelas** (0,0–2,5; 5,0–7,5; 12,5–15,0 s — 60) e **12 fps em microevento** (13,0–14,5 s, 18; justificativa: a frase final se monta em plano inclinado e a câmera a atravessa em <1,5 s). **Total gerado e inspecionado: 159 thumbs** (+ capturas e crop). Inventário computacional dos 484 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 8,36, p90 15,03; 22 grupos diff ≥ 10 em 16 s (~1,4/s), 1 corte candidato (9,57 s) — o movimento é contínuo (câmera 3D), não corte seco. Luma médio baixo, saturação ~22% (branco sobre preto). Áudio: RMS mediano 0,122, silêncio 0,0%, 28 onsets pelo limiar, sem escuta — sincronismo fino é hipótese.
1. **0–4,5 s — a frase tomba.** "The morning" assenta legível (0 s), gira sobre o eixo e vira faixa de luz (1 s); "the feeling is bizarre" entra inclinado, com palavras em planos diferentes e leitura parcial (2–4 s). Gancho **forte**: a primeira frase já nasce girando.
2. **4,5–8,5 s — empilhamento vertical.** "The night is almost over" desce empilhado (5 s); "I still don't know" tomba na diagonal ocupando a altura (6–7 s); a frase vira lâmina de perfil e some (8 s).
3. **8,5–12,5 s — sombras e estrela.** "The shadows yeah, they" atravessa o quadro (9 s), "pretty" gigante com cauda miúda (10 s) e "pretty like a movie star" em escada diagonal (11 s); lâmina fina fecha (12 s).
4. **12,5–16,1 s — Dracula (12 fps).** "Daylight makes me" inclinado (13 s), a frase completa se deita em plano em perspectiva e a câmera avança sobre ela até "Dracula" dominar a base do quadro (14–15 s), cortando no auge.

## Análise de movimento por evento
- **Câmera em túnel:** cada verso é um plano 3D; a câmera orbita/atravessa, gerando foreshortening, blur de proximidade e saída pelas bordas — profundidade por perspectiva real de camada 3D, não parallax de recortes.
- **Legibilidade em dois tempos:** repouso legível curto → travessia ilegível como textura de luz. A palavra-chave ("pretty", "Dracula") recebe a maior escala.
- **Tracking:** não há footage; nada a rastrear. Não chamar de tracking.

## Técnica/visual
- Branco luminoso sobre preto com vinheta de luz; uma única fonte condensada; o sistema é a frase-objeto em espaço 3D.
- Vertical usado como eixo de queda: empilhar, tombar e deitar a frase são gestos que só a altura permite sem encolher a letra.

## Leitura humanizada
Sensação de ler um letreiro caindo num poço escuro. Momento memorável: a frase deitada em perspectiva com "Dracula" crescendo na base (14–15 s). Defeitos: trechos ilegíveis longos (2–4 s); sem respiro visual além do preto.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M236-a-frase-que-tomba](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M236-a-frase-que-tomba.md). Style: [STYLE-M236-branco-tunel-preto](../../BIBLIOTECA-DE-ESTILOS/STYLE-M236-branco-tunel-preto.md). Técnica: [TECH-M236-frase-plano-3d-vertical](../../BIBLIOTECA-DE-TECNICAS/TECH-M236-frase-plano-3d-vertical.md). Ideia original: num edit MPB vertical, cada verso é um plano desenhado pelo motor que tomba na altura do quadro e é atravessado pela câmera, sem fonte/ordem desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, mograph vertical). **Vertical 9:16 nativo de conteúdo: SIM, forte** (medição acima). Limitações: sem escuta; uso da altura parcial nos repousos.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-M236.json` (ended=true, posição final = duração); player `player-passagem-integral-M236.html`; capturas `evidencias/M236/capturas-passagem-integral-M236.jpg`. Inspeção: contato 16 + 4 fps 65 + 8 fps 60 + 12 fps 18 = 159 thumbs em `~/workspace/motor-validacao/etapa-4-lote16/evidencias/M236/`.
