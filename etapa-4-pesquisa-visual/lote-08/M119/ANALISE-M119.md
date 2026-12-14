# M119 — "Jigsaw Falling Into Place" — Kinetic Typography (Woodside TV Live / Jonathan Leon) — metade fixa, cada palavra uma fonte

**Status: ANALISADA_COMPLETA**. **Nível de esforço: INTERMEDIÁRIO** — sistema tipográfico experimental de curta duração (trecho de 68,7 s, adjacente declarado: não é a canção inteira), com tela dividida fixa, troca de fonte/cor/efeito por palavra e acúmulo hierárquico; mais sistema do que o essencial, menos mundo do que o profundo.

## Identificação e acesso
- Obra: kinetic typography estudantil sobre "Jigsaw Falling Into Place" (Radiohead), produzido por **Jonathan Leon** (senior, declarado na descrição), canal/criador do item: **Woodside TV Live**. Adjacente declarado: exercício autoral de tipografia sobre canção de terceiro, trecho inicial da canção (créditos de abertura e de fecho ocupam parte relevante dos 68,7 s) — não é lyric oficial nem a obra musical completa.
- Fonte direta: https://archive.org/details/wtvlca-Jigsaw_Falling_Into_Place_-_Kinetic_Typography — arquivo "Jigsaw_Falling_Into_Place_-_Kinetic_Typography.mp4" baixado do download oferecido pelo archive.org em 2026-12-13 (5.851.119 bytes; item declara data 2026-03-10, adicionado/publicado em 2026-04-04, coerente com a consulta de 2026-12-13; idioma declarado: English).
- **Status de acesso: LOCAL_COMPLETO** do arquivo oferecido (68,7 s). Data de consulta: 2026-12-13.
- Licença/origem: nenhuma `licenseurl` declarada; download oferecido ≠ licença de reutilização — análise interna apenas, não redistribuída; evidências só contato sheets reduzidas.
- Arquivo: 854×480, 29,97 fps, H.264+AAC, 2.058 frames decodificados, SHA-256 `32834596029dcc0961fbe042a1038cc6de9eb1caacae04e7668e105a6972d1d3`.
- Popularidade: só observada no item — 68 downloads no archive.org na consulta; nenhum número de plataforma de origem é alegado.

## Método
Pipeline do lote: todos os **2.058 frames** decodificados e medidos, contato 1 fps + 2 densas a 2 fps (0–15 s, créditos, peça de quebra-cabeça e primeira frase acumulando; 25–40 s, inversão para fundo branco, numeral gigante e acúmulo com fontes contrastantes), envelope/onsets medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção sobre as folhas. Observação separada de hipótese; sincronismo fino não é alegado (sem escuta).

## Inventário temporal (observado/medido)
- Diff mediano 0,02/255, p90 2,97 — a metade direita da tela é uma imagem fixa (mancha/lava-lamp laranja-azul sobre preto) e a esquerda troca palavras em degraus: movimento em pulsos, não contínuo. **7 cortes candidatos** (limiar 18,1; t = 17,35, 19,25, 21,32, 26,29, 27,69, 31,73, 40,27 s); 21 grupos diff ≥ 10 (9 a ≥ 18). Bloco 25–30 s destoa: luma média 138,5 e saturação 11,2% (inversão para fundo branco), contra luma ~48–63 e saturação ~38–52% no resto. Preto total de ~64 s ao fim (bloco 65 s: luma 0).
- Áudio medido: RMS mediano 0,0814, p95 0,0992, máximo 0,1125, silêncio 12,2%, 0 onsets pelo critério de salto — envelope comprimido, sem saltos detectáveis; hipótese apenas, sem escuta.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–15 s — créditos e peça (densa).** Tela dividida desde o primeiro frame: metade direita fixa (mancha orgânica laranja com borda azul sobre preto estrelado), metade esquerda preta onde "Song Credits: RADIOHEAD" surge (0,5–6 s), uma peça de quebra-cabeça vermelha cai e gira com o título dentro (6,5–11 s) e a primeira frase acumula palavra a palavra, cada uma com fonte/cor próprias (11–15 s).
2. **15–25 s — palavra-objeto e dicionário.** Palavras isoladas grandes ("TO", 15 s), verbete de dicionário encenado — palavra serifada com definição miúda abaixo (16 s) —, "EYE" em caixa-alta pesada com acúmulo abaixo (17–18,5 s), "pass" itálico atravessando (19 s), "she" em script rosa (20 s), "AND" gigante (21 s), frase com contorno verde e "back" vazado (22 s), "Not just" manuscrito (23–24 s).
3. **25–40 s — inversão e acúmulo (densa).** A metade esquerda inverte para branco total e o numeral "1" gigante ocupa a tela (24–26 s); a frase se remonta em preto sobre branco com o "2" ainda maior, palavras se sobrepondo (26–28 s); volta o preto com "wish" em fonte de nuvem azul e acúmulo em cascata, "NIGHTMARE" em fonte de terror vermelha (28,5–34 s); nova frase acumulando com "LIGHT" vazado e "FEEL" azul deslocado (34–40 s), repetida em segunda montagem com cores trocadas (37,5–40 s).
4. **40–54 s — título empilhado.** A frase-título se monta em pilha colorida — cada palavra com fonte e cor próprias — e fica montada por ~9 s (40,5–49,5 s), o hold mais longo do vídeo; depois esvazia.
5. **54–69 s — créditos de fecho.** "CREATED BY: JONATHAN LEON" surge palavra a palavra na metade esquerda, ainda sobre a metade direita fixa (54–63 s), desvanece e a tela vai a preto total (~64–68,7 s).

## Técnica/visual
- **Gancho 1–3 s (observado)**: a metade direita fixa e saturada contra o preto — estranheza imediata; mas os primeiros 6 s são crédito, não letra: gancho visual forte, gancho de canção adiado.
- **Sistema tipográfico experimental**: a regra é não ter fonte única — cada palavra ganha fonte, cor, caixa e efeito conforme seu peso semântico (terror para "NIGHTMARE", nuvem para "wish", verbete para "Explain", numeral gigante para a contagem). O acúmulo é hierárquico: palavras novas entram sem apagar as anteriores até a frase fechar, depois o quadro limpa.
- **Metade fixa como âncora**: a imagem da direita nunca muda (diff mediano 0,02) — funciona como capa permanente e contrapeso; toda a variação é tipográfica. A única ruptura é a inversão para branco (25–28 s), que por isso mesmo vira o clímax visual.
- **Hipótese (separada)**: as entradas de palavra provavelmente seguem a voz; sem escuta e sem onsets detectados no envelope, não alego sincronia.
- **Vertical/celular**: a divisão vertical já é quase um formato de celular — metade imagem, metade tipografia empilhada funcionaria em 9:16 com a imagem no topo.
- **Interpretação**: exercício de estudante que trata a letra como material gráfico livre; a irregularidade das fontes é o estilo, e a metade fixa segura a composição enquanto a esquerda delira.

## Leitura humanizada
Sensação: caderno de tipografia ao lado de um lava-lamp. Gancho: a mancha fixa e a peça de quebra-cabeça caindo. Momento memorável: a inversão para branco com o numeral gigante (25–28 s) e a pilha colorida do título segurada por 9 s (40,5–49,5 s). O que a música ganha: leitura palavra a palavra com ênfase gráfica — cada termo vira cartaz. Espontâneo/artesanal/autoral: autoral estudantil declarado, com créditos longos e acabamento irregular assumido. Qualidade × popularidade: sistema claro e transferível, execução simples; popularidade só a observada no item (68 downloads). Por que merece espaço entre 200: é o exemplar mais puro de "cada palavra, uma fonte" com âncora visual fixa — sistema experimental distinto do kinetic de fã já coberto.

## Transferência (sem copiar)
Princípio: `motor-validacao/etapa-4-lote8/fichas/PRINCIPIO-M119-cada-palavra-uma-fonte.md`. Style: `motor-validacao/etapa-4-lote8/fichas/STYLE-M119-lava-lamp-metade-tipografia.md`. Técnica: `motor-validacao/etapa-4-lote8/fichas/TECH-M119-metade-fixa-palavra-que-troca-de-fonte.md`. Ideia original derivada: lyric vertical com metade fixa (foto/textura da canção) e metade tipográfica onde cada palavra ganha fonte/cor pelo sentido, acúmulo até fechar a frase, uma única inversão de fundo como clímax e título empilhado segurado — sem usar canção, palavras, fontes ou imagem da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: arquivo integral oferecido baixado, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: adjacente declarado — trecho estudantil de 68,7 s, não a canção inteira nem lyric oficial; créditos ocupam ~0–11 s e 54–69 s; sem escuta (muted); download oferecido não é licença.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:100), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-14T01:22:45.127Z, fim 2026-12-14T01:23:55.068Z (noite de 2026-12-13 no fuso de Angelo), duração reportada 68,708 s, posição final 68,708 s, `ended=true`, 69 amostras de posição (salto máximo 1,006 s, 0 pausadas), eventos: play@0.0s, playing@0.0s, pause@68.7s, ended@68.7s. Log bruto: `log-reproducao-integral-M119.json`; player: `player-passagem-integral-M119.html`; capturas da janela durante a reprodução: `evidencias/M119/capturas-passagem-integral-M119.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e as duas densas.
