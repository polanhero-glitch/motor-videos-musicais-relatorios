# M070 — *Bad Apple!!* (PV de sombras, 2009) — forma sem rosto

**Status: ANALISADA_COMPLETA**. Território do Lote 5, bloco D (motion/visualizers): motion editorial/gráfico em silhueta — sistema binário preto/branco, personagens legíveis só pelo contorno.

## Identificação e acesso
- Obra: vídeo promocional em animação de sombras ("shadow art PV") para a canção "Bad Apple!!" — música de Masayoshi Minoshima (ALSTROEMERIA RECORDS), vocal de nomico, animação de sombras creditada a あにら (anira) nas descrições de itens relacionados; personagens do universo Touhou. Registro com cautela: o item analisado não declara criador nem licença nos metadados, e a atribuição acima vem de descrições de terceiros sobre a mesma obra, não de página oficial do animador localizada nesta pesquisa. Não classifico como fan edit por prova: descrevo o que as fontes sustentam — PV de sombras assinado por anira segundo os créditos circulantes, sobre canção e personagens de terceiros.
- Fonte direta: https://archive.org/details/TouhouBadApple — arquivo `Touhou - Bad Apple.mp4` baixado do download oferecido em 2026-12-13 (22.711.487 bytes, confere com os metadados; título "Touhou - Bad Apple!! [PV]", data "2009-11-12", sem criador declarado). Versões em HD/remaster com upscale por IA existentes no Archive.org **não foram usadas**, para não analisar uma cópia alterada como se fosse a obra.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 219,48 s, sem créditos finais longos: termina na maçã e na silhueta, ~216–219 s).
- Licença/origem: sem licença declarada; download oferecido não é licença de reutilização. Análise interna apenas, obra não redistribuída, evidências só contato sheets reduzidas.
- Arquivo: 480×360 (4:3), 30 fps, H.264+AAC, 6.569 frames decodificados, SHA-256 `0b5e74f6607ad1562bdabd8c95317685fa83b811716d1dba0dce3bf6719752d3`.

## Método
Pipeline dos lotes anteriores: todos os **6.569 frames** decodificados e medidos (decode integral reduzido a 160 px de largura), contato 1 fps + 2 densas (0–16 s, abertura e a maçã; 110–126 s, músicos e inversão), envelope/onsets medidos sem escuta, passagem integral no Chrome/Xvfb com áudio `muted` e log, segunda passagem pausada sobre as folhas. Sem escuta: a relação silhueta-letra é descrita visualmente e pelo envelope medido, sem transcrição de ouvido. Inventário computacional ≠ inspeção humana de todos os frames.

## Inventário temporal (observado/medido)
- Diff mediano 4,89/255, p90 18,04: movimento contínuo de formas grandes. **54 transições fortes agrupadas** (diff ≥ 25) e 12 picos pelo limiar do pipeline (54,23), estes nas inversões preto↔branco de tela cheia (11,9, 14,7, 15,9, 27,3, 42,0, 50,4, 56,1, 62,7, 152,5, 153,3, 177,8, 217,1 s).
- Luma médio 115,7, saturação 0,0%: sistema binário puro — preto e branco sem cor nem meio-tom relevante. Frames quase parados: apenas 563.
- Áudio medido: RMS mediano 0,337, p95 0,414, máximo 0,481, silêncio 1,7%, 189 onsets — canção densa e contínua (medição, sem escuta).
- Intensidade visual crescente por bloco: diff mediano de bloco de 2,90 (0–30 s) para 7,19 (60–90 s), 9,73 (120–150 s) e 8,01 (180–210 s) — a coreografia adensa até o terço final.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–27 s — a maçã.** Preto, silhueta de costas que se revela, personagem de laço em perfil, outra segurando uma maçã, a maçã caindo e girando sozinha sobre branco (12–14 s, densa), inversão para branco sobre preto com vassoura e céu estrelado (15–27 s). O objeto-título é apresentado como personagem.
2. **~28–62 s — desfile de silhuetas.** Personagens em perfil sobre branco (28–41 s), xícara, inversões rápidas (42–49 s), fileira com bandeirinhas e personagem de maria-chiquinha (50–55 s), duelo de luz (56–59 s) e figuras com armas em fundo preto (60–62 s).
3. **~63–109 s — escalas e lua.** Rostos em close de silhueta branca (63–69 s), barco e foice (70–79 s), portas de luz com personagens (80–89 s), fogo nas mãos (88–92 s), espirais e lua cheia com figura apontando (93–109 s).
4. **~110–149 s — os músicos.** Mão contra a luz (110 s), fila de musicistas em miniatura que cresce até ocupar o quadro — violino, trompete, teclado (110–119 s, densa) —, chapéu e orelhas de coelho em close (120–123 s), inversão para branco sobre preto (124–139 s), olho gigante (140–141 s) e figuras suspensas (142–149 s).
5. **~150–189 s — duelos e objetos.** Personagens com chifres e asas (150–159 s), figura com bola e corrente (160–167 s), maçã caindo de novo (168 s), menina com boneca e queda (170–179 s), partículas e guarda-chuva (180–189 s).
6. **~190–219 s — fecho.** Arco e flecha (190–194 s), constelação e rosto de pontos (196–199 s), portas verticais com figuras (200–209 s), símbolo yin-yang girando (210–213 s), maçã final sobre branco e silhueta com maçã (214–219 s) — o objeto do início fecha a obra.

## Técnica/visual
- **Máscara de silhueta com inversão**: a operação observável é reduzir cada personagem a uma forma chapada — preta sobre branco ou branca sobre preto — e usar a inversão de polaridade como transição e acento (12 picos medidos). A legibilidade vem do contorno: laço, chapéu, orelhas, foice, vassoura. Não afirmo software nem técnica de produção além do observável: forma chapada, escala variável, inversão.
- **Escala como câmera**: a mesma personagem entra em miniatura, cresce até o close e sai — o "zoom" é troca de escala da forma, com a fila de músicos (110–119 s) como exemplo completo: nasce pequena no fundo, avança e vira close de violino.
- **Gancho 1–3 s**: preto e uma silhueta de costas se revelando — gancho de mistério, legível em qualquer tamanho de tela. A maçã caindo (12–14 s) é o primeiro ícone memorável.
- **Arco**: objeto apresentado → desfile de personagens → escalas e lua → músicos → duelos → retorno do objeto. Arco de desfile com moldura (maçã no início e no fim).
- **Imagem × letra**: sem escuta, afirmo o visual: personagens e objetos se sucedem em ritmo de canção (189 onsets medidos, diff crescente por bloco), sem texto em tela — a letra é carregada pela coreografia das formas, hipótese estrutural declarada.
- **Densidade/respiro**: densidade alta e contínua, respiro nos planos de objeto sozinho (maçã, lua, olho) e nas inversões, que funcionam como respiração de polaridade.
- **Tipografia integrada**: nenhuma — a obra prova motion musical completo sem uma letra em tela; o "texto" é o contorno reconhecível de cada personagem.
- **Transições motivadas**: inversão preto↔branco, objeto que atravessa o quadro e vira a próxima cena (maçã, xícara, bola), forma que cresce até cobrir a tela e revela a seguinte.
- **Vertical/celular**: silhueta chapada de alto contraste é o formato mais legível em tela pequena do lote inteiro; personagens em perfil e objetos centrados sobrevivem ao crop 9:16 quase sem perda. É motion editorial pensado, sem querer, para o feed.
- **Interpretação**: identidade sem rosto — quem conhece os contornos reconhece todos; quem não conhece, lê um balé de formas. O sistema binário transforma limitação (sem cor, sem detalhe) em assinatura.

## Leitura humanizada
Sensação: um teatro de sombras em velocidade de videoclipe, em que cada personagem entra, posa e é substituída pela própria sombra invertida. Gancho: a silhueta de costas e a maçã caindo sozinha. Momento memorável: a fila de musicistas crescendo do fundo até o close do violino (110–119 s, densa) — escala virando câmera diante dos olhos. O que a música ganha: um elenco inteiro sem um rosto, e um objeto-emblema que abre e fecha a canção. Espontâneo/artesanal/autoral: autoral de animação de sombras segundo os créditos circulantes, com canção e personagens de terceiros — autoria da forma, registrada com a cautela devida. Por que merece espaço entre 300: é a referência maior de motion binário reproduzível — duas cores, contorno e inversão sustentam um PV inteiro e legível em qualquer tela.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M070](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M070-forma-sem-rosto.md). Style: [STYLE-M070](../../BIBLIOTECA-DE-ESTILOS/STYLE-M070-silhueta-preto-e-branco.md). Técnica: [TECH-M070](../../BIBLIOTECA-DE-TECNICAS/TECH-M070-mascara-de-silhueta-e-inversao.md). Ideia original derivada: edit vertical de MPB em silhueta binária — cantor e objetos da letra como formas chapadas pretas/brancas, inversão de polaridade nos acentos do refrão, escala como câmera e um objeto-emblema da canção abrindo e fechando o vídeo, sem personagens, formas nem estrutura literal da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download (remasters com upscale não usados), inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted); autoria da animação sustentada por créditos de terceiros, sem página oficial do animador localizada e sem licença declarada no item — uso interno; cópia 480×360.

## Registro da passagem integral
- Chrome for Testing/Xvfb, player local `player-passagem-integral-M070.html`, vídeo `muted`, `playbackRate=1.0`, sem seek: eventos registrados [('play', 0), ('playing', 0), ('pause', 219.5), ('ended', 219.5)] — nenhum `seeking`/`seeked`/`waiting`/`stalled`.
- Início 2026-12-13T19:02:04.655Z, fim 2026-12-13T19:08:52.526Z (parede: 408 s para 219.5 s de obra — reproduções em paralelo na mesma VM avançaram abaixo do tempo real estrito, limitação declarada como nos lotes anteriores; `playbackRate` permaneceu 1.0 e a posição avançou monotonicamente).
- 407 amostras de posição (1 por segundo de parede), salto mediano 0.532 s, salto máximo 0.785 s, nenhuma amostra pausada antes do fim, posição final 219.48 s, `ended=true`.
- Capturas da janela em `evidencias/M070/capturas-passagem-integral-M070.jpg` (workspace de validação). Áudio muted: sem escuta, sem alegação de sincronismo fino.
