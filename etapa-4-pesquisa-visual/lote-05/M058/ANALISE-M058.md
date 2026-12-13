# M058 — Anamanaguchi feat. Hatsune Miku, "Miku" (lyric video oficial, 2016) — a palavra quase sussurro

**Status: ANALISADA_COMPLETA**. **Categoria: CONVENCIONAL na função** (lyric video oficial que transcreve a letra), **MÍNIMO na hierarquia** — a palavra é rodapé de uma cena escura quase parada. Cultura Vocaloid japonesa (Hatsune Miku), letra em inglês: não é caso de outro alfabeto, e isso é registrado sem disfarce.

## Identificação e acesso
- Obra: lyric video oficial de "Miku", da banda americana de chiptune Anamanaguchi com a voz sintética japonesa Hatsune Miku, publicado em 2016. A cantora virtual nunca aparece em corpo: só a silhueta no logo, a imagem pequena num monitor de estúdio e a letra em corpo miúdo na base de uma sala escura.
- Fonte direta: https://archive.org/details/mikufthatsunemikulyricvideo — arquivo `Miku ft. Hatsune Miku (Lyric Video).ia.mp4` baixado do download oferecido pelo archive.org em 2026-12-13 (18.592.604 bytes, confere com os metadados; criador declarado: Anamanaguchi; data declarada do item: 2016-05-27).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 238,61 s). Data de consulta: 2026-12-13.
- Licença/origem: nenhuma licença declarada nos metadados; obra protegida — análise interna apenas, não redistribuída; evidências só contato sheets reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 1920×1080, 24 fps, H.264+AAC, 5.725 frames decodificados, SHA-256 `27decfd83c5b667c5ddc9919fbce13575fef5f26d79fde866b6cb24354a3cf4d`. Cópia comprimida, não master — mas a escuridão é da obra, não da cópia (ver luma medido).

## Método
Mesmo pipeline dos Lotes 1–4 (adaptação do piloto M001): todos os **5.725 frames** decodificados e medidos (decode integral 160×90, aspecto preservado), contato 1 fps + 2 densas (0–16 s a 2 fps, parágrafo de abertura e logo; 180–196 s a 2 fps, flashes de luz e trocas de legenda no clímax), envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção com pausas sobre as folhas e eventos. Observação separada de hipótese; sincronismo fino palavra×voz não é alegado (sem escuta) — a correspondência frase/verso é lida do texto em tela.

## Inventário temporal (observado/medido)
- Diff mediano **0,10**/255, p90 1,02 — o mais parado do território; **5.030 de 5.725 frames quase parados** (≤0,6). Só 18 picos de corte detectados e 17 deles estão entre 180,8 e 210,6 s, a cada ~1,9 s: não são cortes, são os flashes de luz do clímax. Fora isso, a obra quase não corta: a câmera desliza devagar sobre a mesma sala.
- Luma médio **15,0**/255 e saturação média 30,4%: a abertura é quase preta (0–10 s: luma 2,1) e mesmo o clímax com flashes fica em 25–28. A legenda miúda vive no limite do contraste.
- Áudio medido: RMS mediano 0,232, p95 0,413, máximo 0,510, silêncio 8,7%, 338 onsets pelo critério de salto — faixa cheia contra imagem quase vazia; envelope não prova correspondência musical.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–13 s — parágrafo e logo (densa).** Preto com parágrafo verde miúdo à esquerda apresentando Miku como estrela pop virtual que entrou no nosso mundo (0–7 s, segurando parado), depois o logo MIKU em verde com a silhueta dela substituindo a letra central (8–13 s). A maior escrita da obra é a abertura — e mesmo ela é pequena.
2. **14–42 s — a sala surge.** Estúdio escuro em CGI: mesa, monitor ainda apagado/branco, caixas de som, LEDs azuis; legenda curta na base ("(oo-ee-oo)", "Miku, Miku"). A câmera desliza lentamente; a cena é maior que a palavra em qualquer medida.
3. **43–95 s — verso e refrão em frase curta.** Legenda de 2–5 palavras por troca na base ("You can call me Miku", "Hiding in your wi-fi", "Anyone can find me", "I'm thinking Miku, Miku", "I'm on top of the world"), sempre no mesmo lugar e corpo; no monitor, imagem pequena dela. Hierarquia estável: ler é opcional, a sala é o assunto.
4. **96–143 s — grafismo no monitor.** Segundo verso ("What's it like to be you?", "Looking in the rear-view", "Make me feel like Superman") com o monitor trocando a imagem dela por vetores neon abstratos que se redesenham (107–143 s) — o único movimento gráfico forte, confinado à tela diegética.
5. **144–179 s — respiro e refrão de volta.** Monitor apaga e reacende com a imagem dela (144–155 s), refrão repetido em legenda miúda (156–179 s), sala ainda escura. A repetição não ganha escala nem cor.
6. **180–214 s — flashes (densa 180–196 s).** A luz da sala pisca forte a cada ~1,9 s revelando mesa, caixas e monitor por instantes (180,5; 182,0; 189,5 s na densa), enquanto a legenda continua miúda e segurando ~2 s por frase ("Where were we walking together?", "I will see you in the end", "Listen to me with your eyes"). Quem grita é a luz, não a letra.
7. **215–238,6 s — apagamento.** A sala escurece de vez, restam formas verdes fragmentadas e LEDs (221–232 s) até o preto com crédito miúdo no fim. A palavra some antes da imagem.

## Técnica/visual
- **Hierarquia invertida**: num lyric video convencional a palavra é o elenco; aqui ela é rodapé estável e a cena escura é a protagonista. Legibilidade é deliberadamente baixa — corpo pequeno, cinza sobre preto, frase fragmentada — e funciona como intimidade forçada: é preciso chegar perto.
- **Presença por procuração**: a cantora só existe como silhueta no logo (8–13 s), imagem no monitor e nome na legenda — tipografia e tela diegética substituem o corpo, coerente com uma voz sintética.
- **Luz como acento tipográfico**: o clímax não cresce a letra; pisca a sala (180–210 s). O acento visual e o acento da palavra são desacoplados.
- **Relação palavra×imagem**: a legenda não ilustra nem é ilustrada; ela sussurra embaixo de uma sala que a ignora — a distância entre as duas é o tema (ela mora na máquina, ele ouve no escuro).
- **Relação com a música (hipótese sem escuta)**: os flashes provavelmente marcam acentos do trecho final; afirmo os eventos visuais medidos, não a sincronia fina.

## Leitura humanizada
Sensação: ouvir alguém que não está na sala — devoção de fã encenada como quarto escuro e aparelho aceso. Gancho 1–3 s: quase nada, um parágrafo verde no preto; é um anti-gancho que seleciona quem fica. Momento memorável: o primeiro flash que revela a sala inteira (180,5 s) depois de três minutos de penumbra. O que a música ganha: a canção sobre uma cantora virtual ganha a encenação exata da sua condição — presença sem corpo, palavra sem palco. Espontâneo/artesanal/autoral: contenção autoral radical para um lyric video oficial; a recusa do espetáculo tipográfico é a assinatura. Por que merece espaço entre 300: é o polo mínimo do território, contraponto direto ao neon multiplicado de M014 e à palavra-escala de M033 — prova que lyric video também pode sussurrar, e mede o custo disso em legibilidade.

## Transferência (sem copiar)
Princípio: `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M058-a-palavra-quase-sussurro.md`. Style: `../../BIBLIOTECA-DE-ESTILOS/STYLE-M058-estudio-escuro-legenda-miuda.md`. Técnica: `../../BIBLIOTECA-DE-TECNICAS/TECH-M058-legenda-pequena-cena-lenta.md`. Ideia original derivada: edit de MPB noturno de ausência/presença mediada — um único aparelho aceso em quarto brasileiro (rádio, celular, vitrola), letra miúda e estável na base, respiros sem texto e um único gesto de luz no refrão, sem personagem virtual, logo nem estúdio da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, categoria convencional-mínima declarada, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted), sincronismo fino é hipótese; cópia comprimida, não é master; obra protegida sem licença declarada — uso interno.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T19:26:59.273Z, fim 2026-12-13T19:30:58.430Z, duração reportada 238,61 s, posição final 238,61 s, `ended=true`, 239 amostras de posição (salto máximo 1,002 s, nenhuma pausada: 0), eventos play, waiting (no início, t=0), playing, pause, ended. Duração de parede 239 s para 238,6 s de vídeo. Uma primeira passagem completa sob contenção de CPU (parede maior que a duração) foi refeita; o log vigente é o da passagem em velocidade normal. Log bruto: `log-reproducao-integral-M058.json`; player: `player-passagem-integral-M058.html`; capturas da janela durante a reprodução (8, 53, 98, 143, 188, 233 s de parede): `evidencias/M058/capturas-passagem-integral-M058.jpg`. Segunda passagem de inspeção pausada sobre contato 1 fps e densas 0–16 s e 180–196 s.
