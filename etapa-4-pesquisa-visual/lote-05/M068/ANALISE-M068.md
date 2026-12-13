# M068 — Norman McLaren, *Dots* (1940) — o mínimo que pulsa

**Status: ANALISADA_COMPLETA**. Território do Lote 5, bloco D (motion/visualizers): experimentação gráfica musical de custo mínimo — desenho direto sobre a película, imagem e som desenhados à mão.

## Identificação e acesso
- Obra: curta de Norman McLaren (1940) feito desenhando diretamente sobre a película com caneta e tinta, imagens e sons criados sem câmera, segundo a descrição do National Film Board of Canada (que o lista com 2 min 30 s). Os créditos em tela da cópia são multilingues e declaram o experimento ("experimental film by Norman McLaren, made without camera" e equivalentes em várias línguas, leitura parcial das cartelas), com título "DOTS" cercado das traduções da palavra (Points, Puntos, Punkt, Punti, Plump, Punten). Autoria sustentável por fonte institucional e créditos da cópia.
- Fonte direta: https://archive.org/details/1940normanmclarendots — arquivo `1940_NORMAN MCLAREN DOTS.mp4` baixado do download oferecido em 2026-12-13 (14.615.229 bytes, confere com os metadados; criador "Norman McLaren", data "1940"). Um item relacionado restrito (`dots_20170314`) não foi usado nem contornado.
- **Status de acesso: LOCAL_COMPLETO** (cópia integral, 143,01 s: cartelas de créditos/título ~0–52 s, corpo do filme ~53–138 s, "THE END" ~139 s e cauda até 143 s).
- Licença/origem: metadados sem licença declarada; download oferecido não é licença de reutilização. Análise interna apenas, obra não redistribuída, evidências só contato sheets reduzidas.
- Arquivo: 640×480 (4:3), 29,97 fps, H.264+AAC, 4.286 frames decodificados, SHA-256 `3e504e81238f2b4fccb18f2a39bd45a104de2098edd8c172d2a6f6a0472dafa7`.

## Método
Pipeline dos lotes anteriores: todos os **4.286 frames** decodificados e medidos (decode integral reduzido a 160 px de largura), contato 1 fps + 2 densas (53–69 s, nascimento do ponto; 90–106 s, formas e constelações), envelope/onsets medidos sem escuta, passagem integral no Chrome/Xvfb com áudio `muted` e log, segunda passagem pausada sobre as folhas. Sem escuta: a relação ponto-som é descrita pelo princípio documentado e pelas curvas medidas, não por percepção auditiva. Inventário computacional ≠ inspeção humana de todos os frames.

## Inventário temporal (observado/medido)
- Diff mediano 0,20/255, p90 0,96 — o menor do lote: o quadro é quase sempre um campo de cor estável com um elemento pequeno. Apenas **1 transição forte** (diff ≥ 25) em toda a cópia: a entrada do "THE END" azul (~140,4 s). Frames quase parados: 3.160 de 4.286.
- Luma médio 39,7, saturação média 63,9%: dois campos saturados dominam — azul dos créditos e vermelho do corpo do filme — com o ponto azul como único ator.
- Áudio medido: RMS mediano 0,009, p95 0,044, máximo 0,085, silêncio 51,6%, nenhum onset pelo critério de salto — sons curtos e espaçados sobre silêncio, compatível com o som desenhado documentado (medição, sem escuta).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–52 s — créditos que se acumulam.** Campo azul onde linhas de texto em várias línguas vão se somando quadro a quadro (0–48 s) até a tela ficar cheia de escrita; título "DOTS" em letras vazadas cercado das traduções (49–52 s). A tipografia se constrói por acúmulo — um visualizer de texto antes do filme.
2. **~53–89 s — um ponto.** Campo vermelho cheio; um ponto azul nasce, pisca, desloca-se e some em intervalos (53–69 s, densa: o ponto aparece e desaparece em ritmo irregular, com uma mancha maior aos ~61,5 s), com longos trechos de vermelho vazio (67–81 s) e retornos mínimos (82–89 s).
3. **~90–119 s — formas e constelações.** O ponto vira mancha, vírgula, estrela e flor (90–108 s, densa), multiplica-se em fileiras e constelações de pontos (96–101, 115–117 s), com formas que nascem, deformam e se apagam sobre o vermelho.
4. **~120–138 s — dispersão.** Pontos e manchas menores, mais espaçados, com explosões de partículas (121, 131 s) e retorno ao quase-vazio.
5. **~139–143 s — "THE END"** em letras vazadas sobre azul, espelhando o título, e fim da cópia.

## Técnica/visual
- **Desenho direto**: o observável é uma forma azul de contorno orgânico e irregular — borda de tinta, não vetor — sobre campo vermelho chapado. A deformação é a animação: o ponto incha, estica, vira estrela, se divide. Princípio de construção: um único elemento com estados (ponto, mancha, forma, constelação) e presença intermitente.
- **Custo mínimo reproduzível**: um campo, uma cor de figura, um elemento. É o visualizer mais barato possível que ainda tem arco — referência direta para soluções de custo baixo do motor.
- **Gancho 1–3 s**: campo azul vazio e a primeira linha de crédito — gancho nulo em feed; o interesse nasce do acúmulo de línguas e, no corpo, do primeiro ponto no vermelho (53 s). Lição: o acúmulo tipográfico dos créditos (0–48 s) é, ele mesmo, um formato de abertura transferível — texto que se constrói até virar textura.
- **Arco**: um ponto → formas → constelações → dispersão. Arco de multiplicação e rarefação, sem clímax de densidade.
- **Imagem × som**: princípio documentado de som e imagem desenhados; na cópia, o envelope medido (silêncio 51,6%, sons curtos) é compatível com eventos visuais espaçados. Sem escuta, não afirmo sincronismo evento a evento.
- **Densidade/respiro**: respiro é a norma (vermelho vazio por segundos); densidade é exceção breve (constelações). É o polo oposto de M064 e o respiro levado ao limite.
- **Tipografia integrada**: créditos multilingues acumulados e título com traduções — a palavra "pontos" em várias línguas cerca o título como os pontos cercam o campo. Tipografia como enxame.
- **Transições motivadas**: nenhuma transição de cena; tudo é nascimento, deformação e apagamento do mesmo elemento.
- **Vertical/celular**: campo de cor + elemento pequeno centrado sobrevive a qualquer crop; em vertical, o vazio vermelho ganha presença e o ponto vira foco absoluto. Legibilidade máxima em tela pequena.
- **Interpretação**: a música como um ser mínimo que acorda, se multiplica e se dispersa. A emoção vem da escassez: cada ponto conta porque quase nunca há nada.

## Leitura humanizada
Sensação: segurar a respiração diante de um campo vermelho esperando o próximo ponto — e ele sempre vem diferente. Gancho: o acúmulo de créditos em todas as línguas até a tela encher de escrita. Momento memorável: a fileira de pontos que se organiza como constelação (99–101 s) depois de tanto vazio. O que a música ganha: um corpo de tinta; o som desenhado vira bicho. Espontâneo/artesanal/autoral: artesanal radical — caneta, tinta e película, sem câmera. Por que merece espaço entre 300: é o limite inferior do visualizer (um elemento, duas cores) e a prova de que presença intermitente e deformação orgânica sustentam atenção sem nenhum asset.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M068](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M068-minimo-que-pulsa.md). Style: [STYLE-M068](../../BIBLIOTECA-DE-ESTILOS/STYLE-M068-ponto-azul-campo-vermelho.md). Técnica: [TECH-M068](../../BIBLIOTECA-DE-TECNICAS/TECH-M068-um-elemento-que-deforma.md). Ideia original derivada: visualizer vertical de MPB com um único elemento orgânico (uma gota, um grão, uma nota desenhada) sobre campo de cor da canção, que nasce nos acentos, deforma no refrão, se multiplica em constelação na ponte e se dispersa no fecho — com abertura de créditos/palavras da letra acumulando até virar textura, sem formas, cores nem estrutura literal da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download (item restrito relacionado não usado), autoria sustentada por fonte institucional e créditos, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted); cópia 640×480 com créditos longos (~0–52 s) antes do corpo do filme; sem licença declarada — uso interno. Nota de diversidade: M067 e M068 são do mesmo autor, com sistemas distintos (colunas/partitura × ponto/deformação) — registrado em `trocas-M064-M070.md`.

## Registro da passagem integral
- Chrome for Testing/Xvfb, player local `player-passagem-integral-M068.html`, vídeo `muted`, `playbackRate=1.0`, sem seek: eventos registrados [('play', 0), ('playing', 0), ('pause', 143.0), ('ended', 143.0)] — nenhum `seeking`/`seeked`/`waiting`/`stalled`.
- Início 2026-12-13T19:02:04.561Z, fim 2026-12-13T19:06:19.468Z (parede: 255 s para 143.0 s de obra — reproduções em paralelo na mesma VM avançaram abaixo do tempo real estrito, limitação declarada como nos lotes anteriores; `playbackRate` permaneceu 1.0 e a posição avançou monotonicamente).
- 254 amostras de posição (1 por segundo de parede), salto mediano 0.560 s, salto máximo 0.800 s, nenhuma amostra pausada antes do fim, posição final 143.01 s, `ended=true`.
- Capturas da janela em `evidencias/M068/capturas-passagem-integral-M068.jpg` (workspace de validação). Áudio muted: sem escuta, sem alegação de sincronismo fino.
