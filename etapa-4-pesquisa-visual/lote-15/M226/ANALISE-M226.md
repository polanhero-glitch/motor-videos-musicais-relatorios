# M226 — "PIXELATED KISSES" (Joji) — Grogery (tipografia-objeto: a frase mora em aparelhos)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — fan edit internacional de tipografia cinética (26,0 s) em que cada verso é encenado num suporte de transmissão: letreiro pixelado, tela de radar, celular antigo, fone, satélite. Sem duplicar obra/editor do corpus M001–M220/extras (conferido por grep no staging).

## Identificação e acesso
- Obra: kinetic typography fan edit de "PIXELATED KISSES", de Joji (título e descrição declaram; versos exibidos: "PIXELATED KISSES / GOT ME GOIN' INSANE / REPLICATE THIS MOMENT FROM / A MILLION MILES AWAY / WAITING FOR THE SIGNAL / BABY NEVER MAKE A SOUND / IF YOU NEVER HEAR FROM ME / ALL THE SATELLITES ARE DOWN"). **Editor/uploader: Grogery** (@grogery2250) — descrição declara "A short kinetic typography edit of PIXELATED KISSES by Joji" — **confiança de autoria: MÉDIA-ALTA para a edição (conta do editor + declaração de fan edit; software não declarado); faixa e objetos 3D de terceiros sem crédito**.
- Fonte direta: https://www.youtube.com/watch?v=NvW2NdP7QGA — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2025-10-31 (timestamp da plataforma). **Status: LOCAL_COMPLETO** (25,994 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização; faixa protegida. Download não é licença.
- Arquivo: 1920×1080 (**16:9 cheio, conteúdo preenchendo o quadro** — cropdetect 1920×1080 em 49/50 quadros amostrados e inspeção visual, sem letterbox; **não é 9:16**), 30 fps, H.264, 779 frames, SHA-256 `018fe4e77191fede9a848531da713f5d74e7f6eae58a97ff2ffdc1f83cecad70`.
- Popularidade observada em 2026-12-14: 321 visualizações, 20 curtidas, 2 comentários (metadados públicos). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON abaixo) + folhas com timestamp visível: contato 1 fps (26 quadros), **4 fps cobrindo 100%** em 5 folhas de até 6 s (104 quadros), **8 fps em 3 janelas** (0,5–3,0 s; 9,5–12,0 s; 12,0–14,5 s — 60 quadros) e **12 fps em microevento** (10,0–11,5 s, 18 quadros; justificativa: a frase se monta sobre o celular palavra a palavra em <1,5 s). FPS original 30; intervalos 1 s / 0,25 s / 0,125 s / ≈0,083 s. **Total gerado e inspecionado: 208 thumbs** (+ capturas da passagem). Inventário computacional dos 779 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 1,57 com p90 21,81; 29 grupos diff ≥ 10 em 26 s (~1,1/s) e 3 cortes candidatos no limiar alto (59,08; em 4,27 s, 12,60 s, 13,43 s) — as trocas são por glitch/blur, não corte seco. Luma médio baixo, saturação alta nos blocos vermelhos (88,6% em 5–10 s). Áudio: RMS mediano 0,088, silêncio 0,0%, 4 onsets pelo limiar adotado, sem escuta — sincronismo fino é hipótese.
1. **0–4,0 s — o letreiro pixelado.** Preto (0–0,25 s), barra vermelha pixelada sobe e resolve em "PIXELATED" (0,50–0,75 s); câmera avança, boca pixelada entra e "KISSES" em script neon se escreve por cima (1,00–1,50 s). "GOT ME GOIN'" acumula embaixo palavra a palavra (1,75–2,75 s) e estrela vermelha explode atrás com "INSANE" em rabisco (3,00–3,75 s). Gancho **forte**: o título é construído como objeto antes do verso.
2. **4,0–6,0 s — glitch e tela.** Varredura de linhas vermelhas (4,00–4,25 s) revela monitor inclinado com "REPLICATE THIS MOMENT FROM" em grade de osciloscópio (4,50–5,25 s); onda de distorção fecha (5,50–5,75 s). A frase vira leitura de instrumento.
3. **6,0–8,25 s — radar.** Campo de radar vermelho com círculos e coordenadas; "A MILLION MILES AWAY" miúdo no centro, quase ilegível de propósito (6,50–7,75 s) — textura de distância, não leitura.
4. **8,25–11,75 s — sinal e celular (8 fps + 12 fps).** Faixa de perigo com "WAITING FOR THE SIGNAL" desliza e assenta (8,50–9,25 s), encolhe para a tela de um celular antigo (9,62–9,75 s) e a frase nova se monta sobre o aparelho: "BABY" script, "never" em etiqueta vermelha sobre a tela, "make" à direita e "a sound" em faixa inclinada que entra girando (10,00–11,25 s a 12 fps), assentando riscada. **Oclusão real**: as etiquetas passam atrás/na frente do corpo do celular em quadros consecutivos.
5. **11,75–13,75 s — parede de repetição e fone (8 fps).** "if you" miúdo explode em "NEVER" gigante sobre parede de "you never hear from me" repetido (12,00–12,50 s); fone de ouvido entra ocluindo as letras e etiqueta "hear from me" assenta no centro (12,50–13,25 s); glitch fecha.
6. **13,75–19,5 s — satélites.** Horizonte curvo vermelho, "SATELLITES" se monta letra a letra com satélite pequeno orbitando (14,00–15,25 s), câmera atravessa a palavra (15,50 s) e "FUCKIN' DOWN" assenta com o satélite carregando "yeah" script (16,25–19,25 s), com glitch breve em 19,00 s.
7. **19,5–26,0 s — título longo.** A frase some, o satélite fica e "PIXELATED KISSES by Joji" assenta (20,25 s) e permanece até o fim (~5,7 s de título, com glitches em 21,00–21,25 s e 22,25 s). Fecho **longo demais** — defeito registrado.

## Análise de movimento por evento
- **Letreiro (0,50–3,75 s):** pixelização que resolve (blur de mosaico → nítido), script que se escreve, estrela que escala atrás; camadas: fundo texturizado / barra / boca / script. Legibilidade alta no repouso.
- **Celular (9,62–11,50 s):** **refinamento 12 fps** — a 4 fps parecia sobreposição; a 12 fps a faixa "WAITING FOR THE SIGNAL" encolhe para dentro da tela do aparelho (match de escala/posição) e as palavras novas entram em sequência com oclusão pelo corpo do celular (etiqueta vermelha cortada pela borda do aparelho em 10,25–10,50 s, "a sound" girando de ~-20° até assentar em 10,83–11,17 s). É integração com objeto, não tracking de footage: o aparelho está parado e a tipografia é coreografada ao redor dele — declarado sem inflar para "tracking".
- **Parede/fone (12,00–13,25 s):** escala extrema da palavra-chave sobre repetição miúda; o fone oclui letras em múltiplos quadros (máscara do objeto sobre o texto).
- **Satélite (14,00–19,25 s):** palavra montada letra a letra, travessia de câmera pela palavra (blur de proximidade em 15,50 s) e objeto que carrega a palavra miúda — profundidade por escala/blur, não por cena 3D completa.

## Técnica/visual
- **Sistema de transmissão:** cada verso mora num aparelho de comunicação (monitor, radar, celular, fone, satélite) — o tema da canção (distância/sinal) vira cenografia.
- **Vermelho sobre preto** com script neon branco como contraponto manuscrito; pixelização como textura do título.
- **Duas escalas:** palavra gigante legível + repetição/coordenada miúda ilegível como textura.

## Leitura humanizada
Sensação de sinal tentando atravessar: cada verso é um aparelho que recebe a frase e falha. Momento memorável: a faixa de perigo encolhendo para a tela do celular (9,6 s). Defeitos: cauda de título de ~5,7 s; trecho do radar quase sem leitura; abertura preta de 0,25 s.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M226-a-frase-mora-no-aparelho](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M226-a-frase-mora-no-aparelho.md). Style: [STYLE-M226-vermelho-sinal-aparelho](../../BIBLIOTECA-DE-ESTILOS/STYLE-M226-vermelho-sinal-aparelho.md). Técnica: [TECH-M226-encolher-para-a-tela](../../BIBLIOTECA-DE-TECNICAS/TECH-M226-encolher-para-a-tela.md). Ideia original: num edit MPB vertical, cada verso mora num objeto desenhado pelo motor (rádio, carta, telefone) e a frase encolhe para dentro dele antes de trocar, sem fontes/objetos desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, tipografia cinética com objetos). Limitações: 16:9 declarado (não 9:16); sem escuta; autoria média-alta (software não declarado).

## Registro da passagem integral
Reprodução visual real em janela do Chrome sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek — detalhes no log bruto `log-reproducao-integral-M226.json`; player: `player-passagem-integral-M226.html`; capturas: `evidencias/M226/capturas-passagem-integral-M226.jpg`. Inspeção visual ampliada: contato 1 fps (26), folhas 4 fps integrais (104), janelas 8 fps 0,5–3,0/9,5–12,0/12,0–14,5 s (60), micro 12 fps 10,0–11,5 s (18) — 208 thumbs inspecionados em `~/workspace/motor-validacao/etapa-4-lote15/evidencias/M226/`.
