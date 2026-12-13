# M016 — Nina Paley, "This Land Is Mine" (2012) — parallax de camadas, a história como friso que anda

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: curta musical de animação digital em camadas (cutout vetorial 2.5D com parallax) de Nina Paley, lançado em 2012 como cena de *Seder-Masochism*: uma história breve e sangrenta de Israel/Palestina/Canaã/Levante em que cada povo que entra em quadro mata o anterior, ao som de "The Exodus Song / This Land Is Mine" (melodia de Ernest Gold, letra de Pat Boone, voz de Andy Williams; jazz instrumental de Quincy Jones nos créditos — descrição do item e créditos no vídeo, 196–212 s). Não é visualizer de álbum nem rotoscopia: é o polo 2.5D/parallax do território, com friso lateral contínuo em camadas.
- Fonte direta: https://archive.org/details/ThisLandIsMine — arquivo "TLIM_5_H264.mp4" baixado do download oferecido pelo archive.org em 2026-12-13 (21.949.945 bytes, confere com os metadados do item; criadora declarada: Nina Paley; data declarada: 2012).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 212,277 s, incluindo créditos). Data de consulta: 2026-12-13.
- Licença/origem: metadados declaram `licenseurl: http://creativecommons.org/licenses/by-sa/3.0/` (CC BY-SA 3.0) para a obra de Paley; a música incorporada tem direitos próprios dos autores/intérpretes creditados. Análise interna; evidências só contato sheets reduzidas.
- Arquivo: 640×360, 23,98 fps, H.264+AAC, 5.089 frames, SHA-256 `3bab4008e4de54f00050c0782d57f8b868963675baed310afedf85c43675fd14`. O item oferece também .mov em HD (572–735 MB), não baixados; a cópia analisada é o MP4 oferecido.

## Método
Mesmo pipeline do Lote 1 (adaptação do piloto M001): todos os **5.089 frames** decodificados e medidos (decode integral 160×90, aspecto preservado), contato 1 fps + 2 densas (18–34 s, primeira morte e a regra do friso; 178–194 s, anjo da morte e cogumelos atômicos), envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome for Testing/Xvfb com áudio `muted` e log, segunda passagem de inspeção com pausas sobre as folhas e eventos. Observação separada de hipótese; sincronismo fino imagem×letra não é alegado (sem escuta).

## Inventário temporal (observado/medido)
- Diff mediano 2,64/255, p90 13,96; 1.399 frames quase parados (≤0,6) — o friso anda devagar e os personagens seguram pose entre golpes. Luma médio 108,2 (céu claro de gradiente), saturação média 31,1% (cor chapada vetorial; o final escuro derruba a média: bloco 180–190 s com saturação 15,6%).
- Só 6 picos de corte detectados (limiar 53,7): 112,6; 153,3; 185,4; 186,2; 186,7; 209,5 s. É a obra com menos cortes do trio: praticamente um plano-sequência lateral de 180 s, com o diff mediano por bloco subindo conforme a multidão e as armas crescem (0,09–0,78 nos blocos 20–60 s; 10,1–13,25 nos blocos 110–190 s).
- Áudio medido: RMS mediano 0,106, p95 0,165, máximo 0,278, silêncio 0,8%, 35 onsets pelo critério de salto — medição declarada, não leitura musical.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–17 s — título e paisagem vazia.** "THIS LAND IS MINE" em letra decorativa azul sobre mapa/água (0–5 s); palmeiras e árvores em camadas de parallax sobre céu em gradiente (6–12 s); a câmera recua e o friso se revela: figuras minúsculas numa paisagem enorme (13–17 s).
2. **17–50 s — a regra do jogo.** Um homem primitivo com lança entra, gesticula para a terra (17–26 s, densa 18–34 s); um segundo homem entra e o mata com a lança (27–28 s), assume o centro e gesticula igual (29–35 s); um arqueiro egípcio o mata (36–39 s) e é morto pelo seguinte (40–49 s). Cada ocupante repete o mesmo gesto de posse sobre o corpo do anterior, que fica no chão do friso.
3. **50–90 s — a multidão cresce.** Sacerdotes e guerreiros com estrela de Davi (54–59 s), batalha com muitos corpos (60–69 s), gregos/romanos de capacete (70–89 s). O friso continua andando para o lado; os mortos se acumulam como camada de chão.
4. **90–120 s — impérios em fila.** Figuras de corte com roupas elaboradas (90–109 s), guerreira de espada enorme (110–112 s), mudança de paleta para azul claro com batalha de escudos (113–119 s).
5. **120–150 s — cruzadas ao tanque.** Cavaleiros cruzados e guerreiros de turbante (120–132 s), oficial britânico de cachimbo em plano maior (135–139 s), fila de homens de branco, tanque e grupo de preto (140–149 s). A escala dos personagens cresce: a história acelera e aproxima.
6. **150–180 s — presente armado.** Confronto de grupos em close (150–159 s), soldados com fuzis em formação (160–169 s), homens mascarados e lançadores (170–179 s). O diff mediano dos blocos é o maior da obra: mais corpos, mais armas, mesmo gesto.
7. **180–212,3 s — anjo da morte e créditos.** O friso se afasta, o céu escurece e uma figura negra alada com halo de caveira surge sorrindo (180–186 s, densa 178–194 s); cogumelos atômicos brotam em fileira aos pés dela (187–195 s) e se multiplicam até cobrir a base do quadro (196–199 s); créditos sobre preto com flores e palmeiras decorativas (196–212 s), fechando com "Copying is an Act of Love" (209–212 s).

## Técnica/visual
- **Parallax em camadas**: céu em gradiente, árvores/palmeiras repetidas em pelo menos dois planos de velocidade, chão ornamentado e personagens em recorte chapado. O mundo anda para o lado; quem entra, mata; quem morre, vira chão. A profundidade é gráfica, não perspectiva: 2.5D de friso.
- **Repetição com variação**: o mesmo gesto de posse, a mesma entrada lateral, o mesmo corpo caído — o que muda é figurino, arma e escala. A leitura histórica é feita por troca de ícone, não por cenário novo.
- **Cor**: chapada e saturada nos figurinos sobre céu claro (saturação média 31,1%, luma alto); a virada para o preto do anjo (180 s em diante) é a única mudança de regime cromático, e por isso funciona como clímax.
- **Tipografia**: só título inicial decorativo e créditos finais ornamentados; nenhuma letra na tela durante a canção. A palavra "mine" do título é a tese que o friso repete sem texto.
- **Relação com a música (hipótese sem escuta)**: a canção romântica de posse ("this land is mine") provavelmente contrasta com a carnificina em friso, e os onsets medidos se concentram em viradas de bloco; afirmo o contraste visual observado e a estrutura, não o sincronismo verso a verso.
- **Interpretação**: é um visualizer de ideia: uma única regra visual (entrar, matar, possuir, morrer) sustentada por 3 minutos sem corte, até a escala explodir no anjo. Para o motor, é a prova de que parallax simples + repetição com variação carrega uma canção inteira.

## Leitura humanizada
Sensação: hipnose de friso — você entende a regra em 30 segundos e fica para ver até onde ela vai, rindo e incomodado ao mesmo tempo. Gancho: a primeira morte aos 27–28 s, seca e sem ênfase, seguida do mesmo gesto de posse do assassino. Momento memorável: o anjo negro sorrindo enquanto cogumelos atômicos brotam em fileira (187–195 s). O que a música ganha: ironia — a declaração de amor à terra vira contagem de corpos. Espontâneo/artesanal/autoral: autoral ao extremo, feito por uma pessoa e distribuído em CC BY-SA com "copying is an act of love" nos créditos. Por que merece espaço entre 300: é a referência limpa de 2.5D/parallax musical com licença aberta, plano-sequência lateral e repetição com variação — gramática diretamente transferível para edit com foto/recorte em camadas.

## Transferência (sem copiar)
Princípio: ver `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M016-friso-que-anda.md`. Ideia original derivada: edit de MPB como friso lateral em camadas — foto/recorte do artista andando sobre fundo em parallax (árvores, casas, letreiros em dois planos), cada verso troca um ícone do cenário (roupa, instrumento, estação) sem cortar, e o refrão faz a escala crescer; desenho, personagens e história próprios, sem reutilizar figuras, gesto ou desfecho da obra.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted), sincronismo fino é hipótese; cópia em 640×360 (MP4 oferecido; .mov HD do item não baixado); licença CC BY-SA 3.0 declarada nos metadados para a obra de Paley, música com direitos próprios.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome for Testing 158.0.8127.107 sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T16:07:54.646Z, fim 2026-12-13T16:11:28.667Z, duração reportada 212,276939 s, posição final 212,276939 s, `ended=true`, 214 amostras de posição (salto máximo 1,002 s, nenhuma pausada), eventos apenas play/playing no início e pause/ended no fim. Log bruto: `log-reproducao-integral-M016.json`; player: `player-passagem-integral-M016.html`; capturas da janela durante a reprodução (8, 53, 98, 143 e 188 s): `evidencias/M016/capturas-passagem-integral-M016.jpg`. Segunda passagem de inspeção pausada sobre contato 1 fps e densas 18–34 s e 178–194 s.
