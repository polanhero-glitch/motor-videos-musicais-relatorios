# M139 — Vulfpeck feat. Joey Dosik, "LAX" — a letra é a moldura oval, o mundo gira dentro

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — tipografia integrada a corpo/cenário de alto apuro gráfico: frase deformada ao longo de moldura oval fixa, câmera circulando pela banda, corpos atravessando e ocluindo as letras, palavra central que tapa o corpo. Adjacente declarado apenas no rótulo: é videoclipe de performance com animações de letra creditadas, não "lyric video" de cartela — mas a letra é o sistema visual da obra.

## Identificação e acesso
- Obra: "LAX", de Vulfpeck com Joey Dosik (voz, sax alto, composição), com Jack Stratton, Woody Goss, Theo Katzman, Cory Wong e Joe Dart; câmera/engenharia de Tyler Duncan e **animações de letra de Rob Stenson**, créditos declarados na descrição da fonte. Oficialidade **alta**: canal da própria banda (Vulf).
- Fonte direta: https://www.youtube.com/watch?v=NzxW8nxgENA — plataforma pública sem login, baixada com `yt-dlp` (`--no-check-certificates`) em 2026-12-13 (noite, fuso de Angelo); upload em 2020-09-04, coerente com a consulta. Sem contorno de DRM/login/paywall.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 230,9 s). Data de consulta: 2026-12-13.
- Licença/origem: nenhuma licença declarada na fonte — obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas.
- Arquivo: 1440×1080 (4:3), 29,97 fps, VP9+Opus, 6.920 frames decodificados, 71.787.457 bytes, SHA-256 `a5f3e1b0aada23179f7af1249bbc904daea0e01482467799a85d626b34d522d9`.
- Popularidade observada na fonte na consulta: 1.368.489 visualizações e 25.101 curtidas.

## Método
Pipeline do lote: todos os **6.920 frames** decodificados e medidos, contato 1 fps + 2 densas a 2 fps (20–35 s: créditos em arco e título "LAX" em anel sobre os músicos; 180–195 s: refrão oval completo com L/LA/LAX ocluindo o saxofonista e anel se fechando), envelope/onsets medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção sobre as folhas. Observação separada de hipótese; sincronismo fino não é alegado (sem escuta).

## Inventário temporal (observado/medido)
- Diff mediano 9,11/255, p90 19,18 — o mais móvel dos três desta entrega (câmera circular + corpos + letra). **30 cortes candidatos** pelo limiar do pipeline (26,30; t = 0,03, 0,57, 1,07, 1,54, 3,84, 48,58, 49,12, 52,89, 55,79, 60,03, 67,53, 79,15, 81,88, 101,30, 115,58, 124,29, 141,71, 153,39, 168,80, 176,21, 180,05, 183,75, 187,49, 191,19, 197,50, 198,63, 202,37, 206,07, 220,95, 228,73 s); 354 grupos diff ≥ 10 (170 a ≥ 18) — fluxo contínuo, cortes são só os picos. Blocos de 5 s com diff mediano entre 5 e 18 durante quase toda a obra; abertura preta com logo (0–5 s, diff 0,0) e créditos finais (225–231 s) são os únicos respiros.
- Áudio medido: RMS mediano 0,2134, p95 0,3532, máximo 0,4714, silêncio 1,7%, 448 onsets pelo critério de salto — faixa densa de banda, sem escuta.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–20 s — logo e banda sem letra.** Círculo branco que encolhe até o logo "vulf" em preto (0–4 s); banda tocando no quintal de tijolo, câmera circulando entre baixo, guitarra e teclados, ainda sem tipografia (4–20 s).
2. **20–35 s — créditos em arco e título-anel (densa).** "VULFPECK FEAT JOEY DOSIK" e "PRESENT THE SONG" deformados em arco sobre as costas dos músicos, com a câmera panoramizando por baixo do texto (20–25 s); título "LAX" azul-ciano gigante no centro, cercado por anel de créditos de composição, ocluindo o saxofonista (26–29 s); o anel se desfaz e a câmera segue circulando (29–35 s).
3. **35–90 s — verso oval.** Frases do verso distribuídas ao longo da oval branca de contorno preto, metade inferior de cabeça para baixo, acúmulo palavra a palavra (35–65 s); refrão oval com "LAX" central (65–72 s); "CAPE TOWN" azul no centro da oval (75–79 s); acentos em script azul ("Baby", 81 s) quebrando a fonte condensada.
4. **90–145 s — oval com cordão e acentos.** Anel/cordão desenhado se fechando sob a frase (90–95 s); "I'LL BE" e "T" azuis no centro ocluindo corpos (97–101 s); versos ovais com câmera entre os músicos (101–130 s), acento "Hey!" em script (124 s); refrão oval com L/LAX (130–133 s) e "CPT" central (138–140 s).
5. **145–195 s — ponte e refrão completo (densa 180–195 s).** Frases ovais mais espaçadas e palavra esticada em faixa azul deformada no centro (160–168 s); refrão oval repetido com acúmulo SHE/PICKS/ME/UP/AT ao redor e L, LA, LAX crescendo letra a letra no centro sobre o corpo do saxofonista (180–183,5 s); anel se desenhando e fechando sob "I LOVE MY BABY SHE'S THE BEST" (184–187 s); repetição do ciclo com a câmera do outro lado (188–195 s).
6. **195–231 s — última volta e créditos de fonte.** Refrões ovais com acentos em script ("pick me up", 204–212 s), L/LA/LAX finais (213–228 s) e créditos finais em preto listando fontes usadas e animações de letra (229–231 s) — a tipografia assina a si mesma.

## Técnica/visual
- **Gancho 1–3 s (observado)**: logo circular minimalista em preto e a banda já tocando — a promessa é groove e enquadramento 4:3, a letra só entra aos 20 s como arco.
- **Deformação em caminho fechado**: a frase é deformada ao longo de uma oval — letras esticam, giram e a metade inferior fica de cabeça para baixo; ler exige acompanhar a volta, como o refrão.
- **Tracking invertido e oclusão**: a moldura tipográfica fica fixa na tela e quem se move é o mundo — câmera circular e corpos atravessam a oval, passam atrás/à frente das letras e são tapados pela palavra central azul (26–29 s; 182,5–183,5 s). Não é tracking no corpo: é o corpo trackeado pela letra.
- **Hierarquia por cor e fonte**: branco condensado com contorno para o verso, azul-ciano gigante para a palavra-chave (LAX, CAPE TOWN, CPT) e script azul para acentos ("Baby", "Hey!", "pick me up") — três vozes tipográficas.
- **Hipótese (separada)**: o acúmulo palavra a palavra ao longo do arco sugere ancoragem no vocal; sem escuta, não alego sincronia fina.
- **Vertical/celular**: a oval 4:3 viraria cápsula vertical em 9:16, com a palavra central ainda ocluindo o corpo; a metade inferior invertida continuaria como ritmo, não leitura.
- **Interpretação**: a canção é espera e volta para casa (LAX); a moldura que gira sem sair do lugar é a espera, e a palavra-aeroporto no centro é o destino tapando quem toca.

## Leitura humanizada
Sensação: estar dentro da roda da banda com a letra desenhada no ar ao redor. Gancho: os créditos em arco sobre as costas e o "LAX" gigante em anel. Momento memorável: L, LA, LAX crescendo sobre o saxofonista dentro da oval completa (182,5–183,5 s). O que a música ganha: o groove vira geometria — a frase volta porque a oval volta. Espontâneo/artesanal/autoral: performance real em quintal com animação de letra creditada e fontes listadas nos créditos; apuro gráfico sem esconder a banda. Qualidade × popularidade: 1,37 milhão de visualizações observadas para um sistema que o corpus ainda não tinha. Por que merece espaço entre 200: é a referência de moldura tipográfica deformada com oclusão corpo/letra em movimento.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M139-a-letra-e-a-moldura-o-mundo-gira](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M139-a-letra-e-a-moldura-o-mundo-gira.md). Style: [STYLE-M139-oval-branco-quintal-tijolo](../../BIBLIOTECA-DE-ESTILOS/STYLE-M139-oval-branco-quintal-tijolo.md). Técnica: [TECH-M139-moldura-oval-fixa-mundo-que-gira](../../BIBLIOTECA-DE-TECNICAS/TECH-M139-moldura-oval-fixa-mundo-que-gira.md). Ideia original derivada: lyric de MPB com roda de músicos filmada em círculo, frase deformada em moldura oval/cápsula fixa, palavra-chave central em cor de destaque ocluindo quem toca e acentos em script — sem usar banda, frases, quintal ou gravação da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral de fonte pública sem login, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted) — sincronismo fino é hipótese; download da plataforma não é licença; rótulo de videoclipe com lyric animations declarado, não lyric de cartela.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:239), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-14T03:01:03.039Z, fim 2026-12-14T03:04:54.672Z (noite de 2026-12-13 no fuso de Angelo), duração reportada 230.914 s, posição final 230.914 s, `ended=true`, 231 amostras de posição (salto máximo 1.007 s, 0 pausadas), eventos: play@0.0s, waiting@0.0s, playing@0.0s, pause@230.9s, ended@230.9s. Log bruto: `log-reproducao-integral-M139.json`; player: `player-passagem-integral-M139.html`; capturas da janela durante a reprodução: `evidencias/M139/capturas-passagem-integral-M139.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e as duas densas.
