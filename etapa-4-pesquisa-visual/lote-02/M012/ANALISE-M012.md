# M012 — Mari Fernandez e Eduardinho dos Teclados, "Farra É Comigo" (2026) — a festa precisa de um corredor

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: videoclipe de "Farra É Comigo", de Mari Fernandez com Eduardinho dos Teclados (single lançado em 05/11/2026, Som Livre; clipe publicado em 06/11/2026). Forró/piseiro atual, com referências de paredão, vaquejada e rodeio.
- Fonte direta: https://archive.org/details/mari-fernandez-e-eduardinho-dos-teclados-farra-e-comigo-mp-4-1080p — arquivo "Mari_Fernandez_e_Eduardinho_dos_Teclados_-_FARRA_É_COMIGO_MP4_1080p.mp4" baixado do download oferecido em 2026-12-13 (76.539.707 bytes, confere com os metadados).
- **Status de acesso: LOCAL_COMPLETO** (item integral, 172,20 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas.
- Arquivo: 1920×1080, 23,976 fps, H.264+AAC, SHA-256 `b51fd723dda899206513242945fc568c734fa6ee801cf8ff1601549c596f2a9d`.

## Método
Pipeline do Lote 1 adaptado: todos os **4.127 frames** decodificados e medidos (diff/luma/saturação/cor/nitidez em 160×90, ffmpeg + NumPy, sem OpenCV), contato 1 fps em 2 folhas + 2 densas (chegada da caminhonete 6–24 s; corredor de luz 78–94 s), envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção pausada sobre as folhas e eventos. Cortes detectados são candidatos por limiar alto (diff ≥ máx(18, p99,5)) e subcontam a montagem real.

## Inventário temporal (observado/medido)
- Diff mediano 8,2/255 (o mais alto dos três desta rodada), p90 17,28; só 262 frames quase parados — a imagem quase nunca assenta: multidão, câmera e luz se movem o tempo todo.
- Luma médio 47,7 (noite), saturação média 41,8%, RGB médio 60,3/47,9/35,0 — quente no conjunto, com acentos teal de farol e céu que a média esconde.
- 20 picos de corte candidatos, quase todos no primeiro minuto (0,88–63,44 s): é onde os cenários se apresentam. Depois, a montagem continua rápida, mas dentro do mesmo mundo, e os picos somem do limiar.
- Áudio medido: RMS mediano 0,383, p95 0,611, máximo 0,786, silêncio 6,3% (concentrado nos créditos finais), 51 onsets estimados (medição apenas, sem escuta).

### Blocos
1. **0–8 s — a festa já começou.** Caminhonete preta de frente, faróis acesos (0 s); multidão dançando diante da parede de caixas de som coloridas (2 s); Mari de roupa clara estampada no meio da roda (3–5 s); Eduardinho ao teclado num corredor de baias com luz quente (6,5–8 s). Nenhuma apresentação lenta: os três ícones (carro, paredão, corredor) aparecem em 8 segundos.
2. **8–28 s — chegadas.** A caminhonete avança e para (8–12 s, densa da chegada), Mari desce de chapéu branco (12,5–13,5 s), homem sobe na caçamba (13,5–14 s), ela aparece a cavalo (20–20,5 s). Eduardinho canta de óculos escuros no meio da multidão (21–26 s) e a roda dança diante do paredão (27–28 s).
3. **28–63 s — roda cheia.** Dança coletiva em planos abertos e closes (28–44 s), Mari de jeans turquesa e chapéu branco cantando para a câmera (37–38 s, 57–62 s), faróis teal varrendo a cena (53–56 s, 60 s), coreografia diante do paredão (63–66 s). A câmera está dentro da festa, não diante dela.
4. **63–90 s — auge e respiro.** Coreografia em fileira (63–69 s), Mari apontando para a câmera (70–76 s), braços para cima e fogo ao fundo (77–81,5 s) — e então o corte para o corredor escuro e simétrico, uma silhueta só ao fundo (82–85,5 s, densa do corredor), Mari caminhando em direção à câmera no eixo (85,5–88 s), Eduardinho sorrindo no mesmo corredor (88–90 s).
5. **90–145 s — segunda volta.** A festa reabre maior: roda com os dois no centro (90–95 s), dançarina de branco em destaque (100–104 s), corredor como moldura alternada dos dois (105–111 s, 125–132 s), trator e fogo (112–115 s), Mari cantando de perto (116–124 s, 128–135 s, 142–143 s).
6. **145–172,2 s — fecho coletivo e créditos.** Os dois juntos diante da multidão (149–165 s), braços erguidos, fogo e luz laranja dominando; créditos finais em preto com logos (163–172 s).

## Técnica/visual
- **Tipografia**: nenhuma durante o clipe; só logos nos créditos finais (163 s em diante). A informação é corpo, luz e cenário.
- **Composição**: multidão como textura viva em quase todo plano; o paredão de caixas coloridas funciona como fundo-padrão repetido; o corredor de baias é o único espaço simétrico e vazio — moldura dos dois cantores e respiro central.
- **Câmera/montagem**: câmera na roda, planos de 1–2 s, diff mediano alto; o respiro do corredor (82–88 s) só funciona porque tudo antes era densidade.
- **Cor/textura**: noite teal×laranja — faróis e céu em teal, galpão, fogo e pele em laranja; chapéu branco e jeans turquesa marcam a cantora em qualquer plano.
- **Relação com a música (hipótese sem escuta)**: o respiro do corredor provavelmente marca ponte ou quebra antes do refrão final; afirmo o contraste visual, não a correspondência com a forma da canção.
- **Interpretação**: a farra como lugar — paredão, caminhonete, cavalo, trator e corredor de baias compõem um território, não um cenário genérico de festa.

## Leitura humanizada
Sensação: estar no meio de uma festa de interior à noite, com a câmera empurrada pela roda. O gancho é a abertura sem respiro: caminhonete, paredão e corredor em 8 segundos, a festa já em andamento. Momento memorável: o corte para o corredor escuro aos 82 s — depois de tanto corpo e luz, uma silhueta só caminhando em direção à câmera. O que a música ganha: um lugar. O piseiro deixa de ser só batida e vira território com ícones próprios. Espontâneo/artesanal/autoral: produção comercial, mas com figurino, cenário e multidão que parecem de festa real, não de estúdio. Por que merece espaço entre 300: é o forró/piseiro de agora (lançamento de novembro de 2026) e ensina o contraste de densidade — festa cheia × corredor vazio — como estrutura.

## Transferência (sem copiar)
Princípio: ver `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M012-festa-precisa-de-corredor.md`. Ideia original derivada: edit de MPB de colagem densa que, no meio, esvazia para um fundo em perspectiva com um único recorte central por alguns segundos e depois reabre a colagem cheia no refrão. Nada da imagem, do figurino ou da cenografia dos artistas é reutilizado.

## Veredito
**ANALISADA_COMPLETA**: item integral baixado da fonte oferecida, inventário completo medido, contato 1 fps + 2 densas, eventos com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted); correspondência letra×cena é hipótese; cortes candidatos subcontam a montagem.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome for Testing 158.0.8127.107 sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T16:07:51.601Z, fim 2026-12-13T16:10:45.419Z, duração reportada 172,199184 s, posição final 172,199184 s, `ended=true`, 173 amostras de posição (salto máximo 1,001 s, nenhuma pausada), eventos apenas play/playing no início e pause/ended no fim. Log bruto: `log-reproducao-integral-M012.json`; player: `player-passagem-integral-M012.html`; capturas da janela durante a reprodução (8/53/98/143 s): `evidencias/M012/capturas-passagem-integral-M012.jpg`.
