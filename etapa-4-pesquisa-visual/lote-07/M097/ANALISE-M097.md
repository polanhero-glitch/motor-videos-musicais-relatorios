# M097 — Alex Gopher, "The Child" (videoclipe oficial) — a cidade feita de palavras

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — justificado porque a tipografia não legenda a cena: ela *é* a cena (arquitetura, rua, veículo, sinalização), com oclusão, perspectiva e profundidade constantes; exige leitura de máscara/profundidade e de transições motivadas pelo deslocamento da câmera, não só de cadência de legenda. **Adjacente declarado**: não é lyric video — as palavras descrevem personagens/objetos da narrativa visual, não transcrevem a letra cantada (sem escuta, nem isso se afirma verso a verso). Entra em B como tipografia-como-objeto/matéria em estado máximo.

## Identificação e acesso
- Obra: videoclipe oficial de "The Child", de Alex Gopher (título declarado no item; cartela final observada: "thechild / CONGRATULATIONS MR GOPHER, IT'S A BOY", ~176–185 s). Direção/autoria visual não declaradas no item — não atribuídas aqui.
- Fonte direta: https://archive.org/details/alex-gopher-the-child-official-music-video — arquivo "Alex Gopher - The Child (Official Music Video).mp4" baixado do download oferecido pelo archive.org em 2026-12-13 (15.956.835 bytes, confere com os metadados; item publicado em 2023-09-29; sem data da obra nem criador declarados nos metadados consultados).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 185,1 s). Data de consulta: 2026-12-13.
- Licença: nenhuma declarada no item; download oferecido não é licença de reutilização. Obra tratada como protegida, análise interna, não redistribuída; evidências só contato sheets reduzidas.
- Arquivo: 640×480 (4:3), 25 fps, H.264+AAC, 4.628 frames, SHA-256 `a24dd3cd534c862d0f38e0f40a74deaeb01023ffe0dc8e65c057c3b3d42b1dd0`. Cópia não-master; conclusões valem para ela.
- Popularidade: **não verificável** a partir do item (downloads do arquivo não medem audiência da obra); nenhum número alegado.

## Método
Pipeline dos lotes anteriores: todos os **4.628 frames** decodificados e medidos (decode integral com aspecto preservado), contato 1 fps + 2 densas a 2 fps (48–68 s, a frase-veículo; 118–148 s, velocidade/hospital), envelope de áudio medido sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção sobre as folhas. Observação separada de hipótese; sincronismo fino palavra×voz não é alegado. Inventário integral no workspace; aqui CSV resumido, métricas e nota. Inventário computacional ≠ inspeção visual humana de cada frame.

## Inventário temporal (observado/medido)
- Diff mediano 4,05/255, p90 14,61; **20 cortes candidatos** pelo limiar do pipeline (33,92; t = 2,80, 21,68, 27,72, 29,40, 39,96, 56,84, 58,28, 65,24, 89,08, 94,72, 98,96, 118,16, 125,16, 129,52, 133,00, 139,28, 140,16, 144,72, 145,52, 146,84 s); 126 grupos de mudança a diff ≥ 10 — a maior parte do movimento é câmera contínua atravessando a cidade de palavras, não corte. Blocos mais agitados: 50–65 s (diff mediano 14,89/10,42/11,63 — a frase comprida passa) e 140–145 s (14,00); mais calmos: 15–20 s (0,35, parede de descrições) e o fecho 175–185 s (1,12/0,01, cartela parada).
- Áudio medido: RMS mediano 0,0661, p95 0,1023, máximo 0,1297, silêncio 2,6%, 0 onsets pelo critério do pipeline — envelope baixo e comprimido nesta cópia (medição; sem escuta, nada se afirma sobre a faixa).

### Blocos (observado nas folhas, com timestamps)
1. **0–8 s — assinatura que vira lugar.** Nome do artista em letras grandes cortadas pelo quadro sobre preto (~0–3 s), clarão branco (~4 s) e a cidade tipográfica ao entardecer (~8 s): prédios são blocos de palavras empilhadas. Gancho: em 3 s o espectador já sabe a regra do mundo — tudo aqui é texto.
2. **8–40 s — personagens como parede de adjetivos.** Interior/rua onde descrições se acumulam em camadas coloridas ("PRETTY FACE / WOMAN / PREGNANT", "BLACK HAIR / PLEASANT FACE / HUSBAND / LITTLE MAN / DARK SUIT", "DREADLOCKS / RASTAMAN / CAR DRIVER", ~16–28 s, retornando ~40, 56–58, 72, 96 s). A palavra não nomeia uma vez: ela *compõe* a pessoa por empilhamento, com oclusão entre camadas (umas tampam as outras) e legibilidade parcial assumida.
3. **40–68 s — a frase vira veículo.** A câmera desce à rua: faixa de pedestre feita de letras deitadas, "CAR" atravessando (~48–51 s) e a frase esticada "VERY VERY LONG CADILLAC" passando como limusine de texto (~52–57 s, densa 48–68 s) — o comprimento da frase *é* o comprimento do carro. Em seguida "TAXI" amarelo cresce, vira "IXAT" ao ser ultrapassado (~60–63 s): ler depende do ponto de vista, e o vídeo sabe disso.
4. **68–118 s — travessia.** Túnel, ponte sobre água com letras nas margens (~76–84 s), cruzamentos, "HOTEL" vertical, parque com "TAXI" ao fundo (~108 s). A cidade muda de bairro/cor (ocre→verde→azul) sem abandonar a matéria: sinalização, fachada e chão continuam sendo palavra.
5. **118–160 s — velocidade e destino.** "SPEED" com setas e capacete tipográfico (~120–128 s), rua de letreiros orientais (~140 s), chegada ao "CENTRAL HOSPITAL" azul (~152–160 s). A narrativa (corrida ao hospital) é contada só por destino escrito e ritmo de travessia.
6. **160–185 s — queda de escala e cartela.** Mergulho entre torres de palavras azuis (~160–172 s), quadro encolhe e a cartela final fixa o título e a piada ("IT'S A BOY"). O mundo de texto se fecha como capa.

## Técnica/visual
- **Gancho 1–3 s (observado)**: nome cortado pelo quadro + promessa implícita da regra; a cidade confirma aos ~8 s.
- **Tipografia integrada (o núcleo)**: três funções simultâneas — *arquitetura* (palavra empilhada = prédio/parede), *objeto* (frase esticada = carro; palavra curta = táxi) e *sinalização* (HOTEL, SPEED, CENTRAL HOSPITAL orientam a narrativa). Profundidade por perspectiva, escala e oclusão reais: letras próximas tampam letras distantes, o chão de letras foge em fuga perspectiva.
- **Transições motivadas**: quase tudo é deslocamento contínuo de câmera; os 20 cortes candidatos concentram-se em mudanças de bairro/capítulo (21,68; 65,24; 118,16; 146,84 s) — cortar equivale a virar a esquina.
- **Legibilidade**: deliberadamente parcial nas paredes de adjetivos (textura antes de leitura) e total nos objetos narrativos (TAXI, SPEED, HOSPITAL). Hierarquia por função, não por tamanho fixo.
- **Vertical/celular**: 4:3 de época; em 9:16 a travessia lateral perderia a fuga — a lição transferível é a matéria, não o enquadramento.
- **Interpretação**: é o limite oposto do lyric convencional: em vez de palavra sobre imagem, imagem *de* palavra. Para o motor, prova que um sistema tipográfico com profundidade sustenta 3 minutos sem nenhum rosto.

## Leitura humanizada
Sensação: passear por uma cidade onde ler e olhar são o mesmo gesto. Momento memorável: a limusine-frase "VERY VERY LONG CADILLAC" (~52–57 s) — a piada visual só existe porque a frase tem comprimento físico. O que a música ganha: um mundo inteiro sem atores, coerente do primeiro ao último frame. Autoral: altíssimo apuro gráfico, sistema único sustentado. Qualidade × popularidade: qualidade de sistema excepcional; popularidade não verificável nesta fonte e não inferida. Por que merece espaço entre 200: é a referência mais completa de tipografia como matéria/objeto do corpus — o teto do que "letra integrada" pode significar para o motor.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M097](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M097-ler-atravessando.md). Style: [STYLE-M097](../../BIBLIOTECA-DE-ESTILOS/STYLE-M097-cidade-feita-de-palavras.md). Técnica: [TECH-M097](../../BIBLIOTECA-DE-TECNICAS/TECH-M097-palavra-arquitetura-oclusao.md). Ideia original derivada: lyric vertical em que a rua de uma canção brasileira é construída com os substantivos da própria letra (prédios = versos empilhados, o refrão passa como veículo comprido), câmera atravessando em fuga — sem usar cidade, frases nem paleta da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: adjacente declarado (não é lyric video); autoria visual e data da obra não declaradas no item; sem escuta (muted) — sincronismo fino é hipótese; cópia 640×480 não-master.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:94), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T20:59:14.056Z, fim 2026-12-13T21:05:11.922Z, duração reportada 185.179138 s, posição final 185.179138 s, `ended=true`, 357 amostras de posição (salto máximo 0.725 s, nenhuma pausada: True), eventos: play@0s, playing@0s, pause@185.2s, ended@185.2s. A duração de parede excedeu a do vídeo por contenção de CPU da VM (rate nominal 1, sem seek/pausa), declarado como limitação. Log bruto: `log-reproducao-integral-M097.json`; player: `player-passagem-integral-M097.html`; capturas da janela durante a reprodução: `evidencias/M097/capturas-passagem-integral-M097.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e as duas densas.
