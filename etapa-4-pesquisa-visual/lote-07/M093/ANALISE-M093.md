# M093 — Roberto Carlos, "Esse Cara Sou Eu" (Official Lyric Video, 2012) — sistema geométrico azul, "eu" concêntrico

**Status: ANALISADA_COMPLETA**. **Nível de esforço: INTERMEDIÁRIO** — tipografia animada com sistema próprio (formas que desenham o objeto citado, palavra-centro com anéis), sem oclusão/profundidade complexa; análise focada em sistema, hierarquia e cadência, sem métrica inútil.

## Identificação e acesso
- Obra: lyric video oficial brasileiro de Roberto Carlos, "Esse Cara Sou Eu". O item declara criador Roberto Carlos, data 2012-10-19 e descrição "Music video by Roberto Carlos performing Esse Cara Sou Eu. (C) 2012 Amigo Records" — **oficial** pela declaração do item; o uploader do archive.org é terceiro (coleção mirrortube), ou seja, editor/lançamento ≠ uploader. É o achado brasileiro da busca deste lote (ver `../trocas-M093-M096.md`): não é MPB de nicho, é pop romântico de massa, mas o sistema gráfico é autoral e distinto do lyric BR já coberto (palavra-monumento M053, pictograma M054, estrofe-serifa M055/M073, halo M074, capa M075).
- Fonte direta: https://archive.org/details/youtube-fxtkVjBoDGg — arquivo "fxtkVjBoDGg.mp4" baixado do download oferecido pelo archive.org em 2026-12-13 (18.949.050 bytes; item adicionado ao archive.org em 2025-03-29).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 274,4 s). Data de consulta: 2026-12-13.
- Licença/origem: nenhuma `licenseurl` declarada no item; descrição declara © 2012 Amigo Records — tratado como obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 1920×1080, 23,976 fps, VP9+AAC em contêiner MP4, 6.579 frames decodificados, SHA-256 `6c17c6000f45638db02051540f4fafcef7d6cb7ed8ffbb910df04a9d3e386d09`. A cópia não é master; conclusões valem para ela.
- Popularidade: **não verificável** a partir do item (nenhuma visualização do lançamento original exposta); nenhum número é alegado.

## Método
Pipeline do lote: todos os **6.579 frames** decodificados e medidos (decode integral reduzido, aspecto preservado), contato 1 fps + 2 densas a 2 fps (15–30 s, frase que se monta e relógio desenhado; 145–160 s, refrão palavra-centro), envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção com pausas sobre as folhas. Observação separada de hipótese; sincronismo fino letra×voz não é alegado (sem escuta). Inventário integral no workspace; aqui vão CSV resumido, métricas e envelope. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Inventário temporal (observado/medido)
- Diff mediano 0,14/255, p90 6,79, máximo 33,28 — obra de versos quase parados e refrões agitados. **12 cortes candidatos** pelo limiar do pipeline (18,0; t = 28,36, 53,39, 72,57, 99,47, 145,77, 152,69, 180,01, 186,73, 233,36, 240,24, 247,00, 253,84 s); 50 grupos de mudança a diff ≥ 10 (22 a ≥ 18). Luma médio 99,4, saturação média 58,6%, RGB médio (61,2, 98,2, 138,8) — azul dominante medido. Blocos de refrão (55–60, 100–105, 145–160, 180–195, 235–260 s) têm diff mediano 3,8–6,7; blocos de verso, 0,0–0,5. Capítulos brancos (15–25 s, 70–85 s) derrubam a saturação para 1,8–4,1%.
- Áudio medido: RMS mediano 0,1286, p95 0,2863, máximo 0,4002, silêncio 2,6%, 251 onsets pelo critério de salto (hipótese de envelope; sem escuta).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–15 s — título e entrada no sistema.** Cartela "Roberto Carlos / ESSE CARA SOU EU" em azul, depois formas e linhas introduzem o vocabulário geométrico. Gancho de reconhecimento (nome/título), não de promessa.
2. **15–30 s — a frase se monta e o objeto se desenha (densa).** Sobre fundo branco, "O cara que pensa em você toda hora" acumula palavra a palavra sobre uma linha-base (15,5–17,5 s); a linha então vira o relógio: traços do mostrador entram (19–21 s), empurram o texto para a direita e "Que conta os segundos se você demora" se monta ao lado enquanto os ponteiros giram (22–28 s). Corte a 28,36 s para o capítulo azul: círculo cresce e recebe "Que está todo o tempo" (28,5–29,5 s).
3. **30–145 s — versos em formas que variam.** Faixas diagonais, retângulos que crescem com a frase dentro, semicírculo que nasce na base ("De manhã você acorda", ~130 s), capítulos branco×azul alternando; o "eu" já aparece em círculos concêntricos nos refrões intermediários (~50, ~100 s). O texto dos versos é miúdo e fino; a forma é quem ocupa o quadro.
4. **145–160 s — refrão palavra-centro (densa).** "Esse" (145 s) → "cara" (145,5 s) → "eu" (146 s) trocam palavra a palavra em fonte grande; a partir do "eu", círculos concêntricos nascem e expandem até sair do quadro (147–151,5 s), o ciclo recomeça ("Esse / sou / eu", 152–153,5 s) e os anéis voltam a pulsar (154–160 s). É o momento-sistema da obra.
5. **160–274 s — repetição com variação e fecho.** Versos em azul com fragmentos geométricos (160–180 s), refrões concêntricos (180–195 s, 233–260 s), e fecho com a capa/foto do artista (~260 s em diante, diff mediano 0,0 — imagem parada de encerramento).

## Técnica/visual
- **Gancho 1–3 s (observado)**: nome + título em cartela azul limpa. Fraco como gancho de feed, coerente como lyric oficial de artista consagrado: quem clica já sabe o que é.
- **Tipografia integrada**: dois regimes — verso miúdo que se monta sobre linha/forma e refrão de palavra única grande. A integração é com a geometria: a forma citada (relógio) é desenhada por linhas e desloca o texto; o pronome vira centro emissor de anéis. Não há foto, rosto nem cenário até o fecho.
- **Transições motivadas**: inversão de capítulo branco↔azul e crescimento da forma seguinte a partir da anterior (linha→relógio→círculo); cortes candidatos concentram-se nas viradas de refrão.
- **Vertical/celular**: obra horizontal; o texto de verso, fino e miúdo, sofreria em celular — o refrão de palavra única, ao contrário, é legível em qualquer tamanho. Lição de hierarquia: o que precisa ser lido de longe é uma palavra só.
- **Interpretação**: lyric oficial BR de 2012 já tinha sistema gráfico próprio fora do foto+palavra; a declaração romântica vira geometria porque o "eu" é literalmente o centro do quadro.

## Leitura humanizada
Sensação: calma azul, quase meditativa, com o refrão pulsando. Gancho: o título e, depois, o "eu" que irradia. Momento memorável: o relógio se desenhando e empurrando a frase (19–28 s) e os anéis do refrão (147–151 s). O que a música ganha: uma imagem da insistência — cada retorno do refrão emite de novo. Espontâneo/artesanal/autoral: autoral de estúdio, sistema consistente do início ao fim. Qualidade × popularidade: qualidade de sistema alta para lyric oficial da época; popularidade não verificável e não inferida. Por que merece espaço entre 200: é a prova, com fonte legítima, de lyric oficial brasileiro com sistema tipográfico-geométrico próprio — o contraponto ao básico BR já coberto e referência direta para MPB romântica no motor.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M093](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M093-o-eu-e-o-centro.md). Style: [STYLE-M093](../../BIBLIOTECA-DE-ESTILOS/STYLE-M093-azul-geometrico-eu-concentrico.md). Técnica: [TECH-M093](../../BIBLIOTECA-DE-TECNICAS/TECH-M093-sistema-geometrico-palavra-centro.md). Ideia original derivada: lyric de MPB romântica em que cada verso desenha com linhas o objeto citado deslocando a frase, e o refrão elege uma palavra-centro que emite formas próprias a cada repetição — sem usar paleta, anéis, letra ou gravação da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: autoria do estúdio de motion não declarada no item; sem escuta (muted) — sincronismo fino é hipótese; cópia VP9 de terceiro, não master.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:93), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T21:09:01.634Z, fim 2026-12-13T21:13:54.962Z, duração reportada 274.413424 s, posição final 274.413424 s, `ended=true`, 293 amostras de posição (salto máximo 1.002 s, 0 pausadas), eventos: play@0.0s, playing@0.0s, pause@274.4s, ended@274.4s. Log bruto: `log-reproducao-integral-M093.json`; player: `player-passagem-integral-M093.html`; capturas da janela durante a reprodução: `evidencias/M093/capturas-passagem-integral-M093.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e as duas densas.
