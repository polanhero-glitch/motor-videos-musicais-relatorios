# M005 — *A Colour Box* (1935), Len Lye

**Status: ANALISADA_COMPLETA** (critérios do protocolo/aditivo §9; ressalva de licença abaixo).

## Identificação e acesso
- Obra: *A Colour Box*, animação direta (pintura/raspagem sobre a película), Len Lye, GPO Film Unit, Reino Unido, 1935. Música: "La Belle Créole", Don Baretto and His Cuban Orchestra (rumba) — **ligação latino-americana do trio: a estrutura rítmica é de orquestra cubana**.
- Fonte: Internet Archive, item `A_Colour_Box`, download oferecido na página do item. URL direta do item: https://archive.org/details/A_Colour_Box · arquivo baixado: https://archive.org/download/A_Colour_Box/A_Colour_Box_512kb.mp4
- Data de consulta/download: 2026-12-13. **Status de acesso: LOCAL_COMPLETO** (obra integral baixada da fonte que oferece download).
- Licença/origem: o item do Archive **não declara licença** nos metadados (sem `licenseurl`); não se afirma domínio público. O BFI descreve o filme como registro público governamental preservado pelo BFI National Archive. Uso aqui: análise interna; evidências só contato sheets reduzidas; obra não redistribuída.
- Arquivo analisado: derivativo 512kb do Archive, 320×240, 29,97 fps, 186,55 s (3:07), 5.591 frames de vídeo + AAC; 13.879.867 bytes; SHA-256 `f70fe44818c20c2102ab04190b5825659e280a21a1088c92f6097c1ecc3703cb`. Limitação: cópia desbotada (dominante amarelo/verde-oliva) e de baixa resolução — cor original Dufaycolor era mais vibrante; conclusões de cor valem para esta cópia.

## Método (piloto M001 reaplicado)
Inventário integral dos 5.591 frames decodificados e medidos (`inventario-M005-frames.csv`: frame, timestamp, diff médio, % pixels mudados, luma, saturação, RGB médio; script em `../script-inventario-frames.py`, adaptado do `script-analise-movimento.py` do M001 sem OpenCV, ausente na VM). Contato sheets 1 fps (2 folhas) + densas de 3 eventos em `../evidencias/M005/`. Áudio apenas medido (RMS/onsets por fluxo espectral, `audio-medicao-M005.json`), **sem escuta alegada**.
- **Passagem integral**: 2026-12-13, Chrome for Testing 158.0.8127.107 sobre Xvfb (display virtual), página local mínima com `<video>` muted, `playbackRate=1.0`, sem seek: início 2026-12-13T15:27:04.105Z UTC, fim 2026-12-13T15:30:11.297Z UTC; duração reportada 186.55 s, posição final 186.55 s, `ended=true`; eventos apenas play/playing no início e pause/ended no fim (nenhum seeking/seeked/waiting/stalled); 186 amostras a cada 1 s, nenhuma pausada, rate 1 em todas; tempo de relógio play→ended 187.1 s. Áudio muted, sem escuta alegada. Log bruto: `log-reproducao-integral-M005.json`; captura de verificação durante a reprodução em `../evidencias/M005/captura-passagem-seq-35s.jpg`. Tentativa anterior em paralelo (3 players) foi descartada por esticar o relógio por contenção de CPU e refeita sequencialmente; log da tentativa guardado como `log-tentativa-paralela-M005.json`.
- **Segunda passagem (pausas/inspeção)**: contato sheets 1 fps lidas integralmente + densas dos eventos abaixo com timestamps.

## Inventário temporal (observado/medido)
Diff mediano entre frames **11,89/255** (o maior dos três deste trio; M001: 8,9), p90 31,79, máximo 74,69; só 194/5.591 frames quase parados (diff ≤ 0,6, concentrados no preto inicial/final e nos cartões de preço); 5.056 frames com diff > 2. Não há "cortes" no sentido clássico: os 25 picos acima do limiar (diff ≥ 50,28) são trocas de motivo pintado, não cortes de cena — a imagem é um fluxo contínuo de motivos.
Blocos (observação das contato sheets):
- 0–4,7 s: preto; linhas onduladas surgem (~4–5 s).
- 5–15 s: cartão "The G.P.O. FILM UNIT presents—" com bolhas/manchas pintadas invadindo o texto.
- **15,0–17,0 s: morph tipográfico** — o cartão se desfaz letra a letra e "A COLOUR BOX by LEN LYE" se monta no mesmo campo (densa `denso-titulo-15-18s.jpg`): as letras não cortam, elas **atravessam** umas às outras com manchas por cima.
- 17–22 s: crédito "Print: Dufaycolor / Sound: Visatone-Marconi" sob bolhas.
- 22–127 s: motivos abstratos em fluxo — faixas onduladas verticais, grades/hachuras finas (43–50 s, 70–79 s), triângulos, círculos concêntricos, pontos e manchas (86–99 s), sempre em movimento de descida/deriva (a película pintada "escorre").
- **128–160 s: tipografia postal** — "G. P. O." letra a letra (128–132 s), círculos, depois "CHEAPER / PARCEL / POST" palavra por palavra (136–141 s, densa), e a tabela de preços como animação de números: "3 lbs. 6d." → "4 lbs. 7d." → "5 lbs. 8d." … "15 lbs. 1/–" (145–160 s), cada linha deslizando/fundindo na seguinte.
- 161–175 s: volta o fluxo abstrato (faixas, pontos).
- **176–181 s: reprise** "CHEAPER PARCEL POST" agora **sobre** as hachuras em movimento (texto e fundo disputando o mesmo plano), 182–183 s grades finais, 184 s "THE END", preto.

## Inspeção detalhada de eventos
- **Entrada de texto sem corte (136,0–141,5 s)**: "CHEAPER" entra deslizando da direita já com textura de carimbo (136,0–137,0 s), dissolve-se em bolhas (137,5 s), "PARCEL" nasce como contorno vazado que se preenche (138,0–139,0 s), é varrido por faixas (139,5 s) e "POST" surge em contorno grosso (140,0–141,0 s) antes de afundar nas bolhas (141,5 s). Três palavras, três modos de entrada — deslize, contorno→preenchimento, carimbo — nenhum é fade simples.
- **Morph de cartão (15,2–16,6 s)**: em ~1,4 s o texto antigo perde letras pela esquerda enquanto o novo nasce por cima; manchas pretas funcionam como oclusão temporária que esconde a troca (a mancha cobre, a letra muda atrás dela).
- **Números como coreografia (145–160 s)**: a tabela de preços não é lida, é **ritmada** — cada peso/preço ocupa ~1–2 s, desliza para fora enquanto o próximo entra; a informação vira pulso.
- Movimento/easing aparente: não há easing digital; o movimento é o da mão e da película — deriva contínua com acelerações irregulares, tremido de registro. Hipótese (não medição): as trocas de motivo tendem a cair em ataques da rumba — os onsets medidos são densos (193 picos z>2,2 em 186 s ≈ 1/s) e os picos de diff se agrupam (ex.: 80,1–83,8 s, cinco picos em 3,7 s), compatível com frases musicais, mas sem escuta não se afirma sincronia fina.

## Análise técnica (observação × interpretação)
- Tipografia: sans-serif espaçada de cartão oficial, tratada como **material** — carimbo, contorno, mancha por cima, deslize. O texto nunca está "sobre" um fundo limpo; ele está **dentro** da pintura.
- Composição/camadas: plano único sem profundidade fotográfica; a "camada" é a oclusão por mancha/bolha. O quadro inteiro é textura — não há figura/fundo estáveis.
- Cor/textura (nesta cópia): amarelo-esverdeado dominante, saturação média medida 70,2%, luma média 60,4 — imagem escura e saturada, com grão e riscos da película como textura permanente.
- Relação com a música (sem escuta): a estrutura em blocos (fluxo → texto → preços → fluxo → reprise do slogan) espelha forma de canção com refrão visual: o slogan postal volta no fim como refrão (176–181 s). Interpretação: Lye compõe o filme como a rumba — motivo, variação, refrão — e a publicidade entra como letra da música.

## Leitura humanizada (interpretação)
Sensação: olhar dentro de uma caixa de tinta enquanto alguém dança com ela — alegria física, quase tátil. Gancho: nos primeiros segundos o cartão oficial é invadido por bolhas; a instituição vira brincadeira antes de qualquer "conteúdo". Momento memorável: **140 s, o "POST" em contorno que parece carimbado na tela** e logo afunda — a palavra tem peso e some como tinta na água. O que a música ganha: a rumba ganha corpo visível; cada motivo novo é um instrumento entrando. Artesanal/autoral: tudo é mão — pincelada, raspagem, carimbo torto; nenhum frame é igual ao anterior e essa irregularidade é o charme. Princípio sem copiar: **texto como material molhado** — a palavra entra, é manchada, afunda e volta como refrão, em vez de legenda limpa sobre fundo. Ideia original para edit MPB: num samba, a letra nasce como carimbo de borracha sobre papel de embrulho amarelado, cada verso carimbado torto no ataque, manchas de café/tinta cobrindo a troca de verso, e o refrão volta carimbado por cima das hachuras do papel — sem copiar motivos nem paleta do Lye. Por que merece espaço entre 300: é a referência mais antiga e mais pura de "tipografia que dança com a música sem ser legenda", e ainda traz a rumba cubana como ponte latino-americana para pensar MPB.

## Cards
Style/Technique/Princípio em `../../BIBLIOTECA-DE-ESTILOS/STYLE-M005-texto-molhado.md`, `../../BIBLIOTECA-DE-TECNICAS/TECH-M005-oclusao-por-mancha.md`, `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M005-slogan-refrao.md`.

## Veredito
Método cumprido: acesso e licença declarados (com a ressalva de licença não declarada no item), obra integral, inventário de todos os frames, contato sheets 1 fps + 3 densas, eventos com timestamps, observação/hipótese separadas, cards produzidos. **ANALISADA_COMPLETA**.
