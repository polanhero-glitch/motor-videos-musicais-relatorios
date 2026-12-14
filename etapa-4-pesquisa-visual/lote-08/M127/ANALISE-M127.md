# M127 — Oskar Fischinger, *An Optical Poem* (1937)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: matriz canônica da visual music ainda ausente no corpus (Fischinger não entrou nos lotes anteriores por acesso); sistema de famílias geométricas por seção, de custo baixo e diretamente transferível ao motor. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *An Optical Poem*, Oskar Fischinger, 1937 (feito para a MGM; algumas fontes datam 1938 pelo lançamento), sobre a Segunda Rapsódia Húngara de Franz Liszt — título e compositor declarados no cartão de abertura da própria cópia ("Second Hungarian Rhapsody / Franz Liszt / Technicolor", visível em 0–10 s). Formas de papel recortado fotografadas quadro a quadro, segundo as fontes consultadas.
- Fonte legítima com download oferecido: https://archive.org/details/1937OSKARFISCHINGERANOPTICALPOEM — item "1937 OSKAR FISCHINGER AN OPTICAL POEM", creator declarado Oskar Fischinger, data declarada 1937, publicado no archive.org em 2018-07-08 (publicdate/addeddate conferidos nos metadados: 2018-07-08 06:15:00, anterior à consulta), uploader `info@alibros.eu`, coleções opensource_movies/community; autoria do upload distinta da autoria da obra. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: derivado .ogv oferecido pelo próprio item (`1937_OSKAR FISCHINGER_AN OPTICAL POEM.ogv`, Theora), 29.296.147 bytes, 532×300 com pillarbox preto (imagem útil 4:3), 29,97 fps, 383,08 s, SHA-256 `db81da225e891cef4ab4ae4b47446dcb16eeabcdfdee5b48b5747b2ab18973a6`. O arquivo MPEG4 maior do item (564.001.042 bytes, 1280×720) não foi baixado; conclusões valem para o derivado, inclusive as cores, que não são o Technicolor original.
- Licença: nenhuma licença livre declarada no item. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: o item registrava 4.769 downloads no archive.org na consulta de 2026-12-13 (número público do item); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (383 thumbs) e densas a 2 fps de 75–90 s e 235–250 s, em `~/workspace/motor-validacao/etapa-4-lote8/evidencias/M127/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 11.481 frames decodificados, diff mediano 2,52, p90 8,27, máximo 107,05; 3.138 frames quase parados e 6.452 com diff > 2. Limiar de corte 24,14 → 47 cortes candidatos (em geral troca de família/campo, não corte de câmera); grupos diff ≥ 10 = 238 e diff ≥ 18 = 76. Luma médio 66,6, saturação média 70,4%, RGB médio [54,6; 25,5; 119,6] — azul profundo dominante. Envelope: RMS mediano 0,0595, p95 0,0912, máximo 0,1411, silêncio 3,1%, 1 onset pelo critério do pipeline (a 145,3 s), sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–10,8 s** — cartão de abertura azul com título/compositor/Technicolor; diff mediano dos blocos iniciais ~0,26, quase parado. Corte medido a 10,844 s.
- **10,8–55,3 s** — círculos rosa/magenta de tamanhos contrastantes sobre azul, entrando, flutuando e se ocluindo; um círculo grande domina por vez (20 s, 29–32 s, 38 s). Cortes medidos a 19,786; 28,695; 32,332; 38,205; 47,814; 55,289 s.
- **55,3–90,0 s** — círculos menores em cascata sobre uma "colina" clara (55–76 s) e virada de família: anel concêntrico verde/amarelo/rosa (77 s) que se multiplica em enxame diagonal de anéis pequenos e some de baixo para cima (78–86 s, densa 75–90 s), voltando a círculos claros (86,5–90 s). Bloco 80–85 s com diff mediano 10,62, o maior da obra.
- **90,0–144,0 s** — quadrados turquesa em grade irregular sobre azul texturizado (91–119 s), fileiras de traços claros como pauta (112–131 s) e triângulos brancos em formação crescente (138–144 s). Cortes medidos a 104,104; 119,987 s.
- **144,0–176,0 s** — retorno dos círculos rosa grandes sobre azul (145–175 s), com corte medido a 145,012 e 169,269 s; diff mediano dos blocos 145–175 s entre 0,71 e 1,79, trecho mais calmo.
- **176,0–240,4 s** — campo magenta de partículas douradas com círculos claros flutuando (176–234 s; luma dos blocos 195–220 s entre 84,7 e 90,7, os mais claros), depois quadrados turquesa de novo (235–240 s, densa 235–250 s).
- **240,4–299,8 s** — círculos magenta com contorno azul enchendo a tela e crescendo até um só dominar (240–263 s; rajada de cortes medidos a 246,0–251,0 s), enxame multicolorido sobre azul (264–277 s) e campo de pontos com círculos vermelhos/amarelos (278–299 s).
- **299,8–355,8 s** — textura de bolhas/partículas roxas (300–329 s; saturação dos blocos 310–320 s cai a 37,3–38,0%), círculos claros grandes sobre o campo de pontos (330–354 s; luma até 104,3 no bloco 330–335 s) e retorno ao azul (355 s).
- **355,8–383,1 s** — fecho geométrico rápido: fileiras de quadradinhos coloridos (356–371 s), triângulos multicoloridos (372–376 s), círculos finais (376–377 s), cartão "THE END" (377–379,5 s) e preto (380–383,1 s; luma do bloco final 0,5).

Hipótese (não observação): a correspondência forma↔frase da rapsódia de Liszt é o projeto declarado da obra, mas sem escuta não se afirma sincronismo fino plano a plano; afirma-se a troca de família por seção, visível nas folhas. A técnica exata (papel suspenso por fios, segundo terceiros) também não é separável nesta cópia.

## Técnica/visual

Sistema: um campo de cor, uma família geométrica por seção, três escalas (acento grande, médio, enxame pequeno), entrada/saída pelas bordas e oclusão suave — a "orquestra" vira geometria sem personagem, cenário ou letra. O que ensina ao corpus: a matriz histórica do visualizer de formas, distinta de Len Lye pintado (M005), McLaren desenhado no filme (M067/M068), Whitney generativo (M107/M108) e Duchamp tipográfico (M109); custo de reprodução baixo, regra explícita.

## Leitura humanizada

É música para os olhos em estado puro: círculos que respiram, anéis que viram enxame, quadrados que marcham em grade. Mesmo sem som, a troca de família marca as seções como uma mudança de naipe, e o círculo gigante que enche a tela (246–251 s) funciona como um acento orquestral visível. Para o motor, é o ancestral direto de qualquer visualizer de formas — e continua elegante porque a regra é simples e nunca é quebrada à toa.

## Transferência (sem copiar)

- Estilo: [STYLE-M127-circulos-sobre-azul.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M127-circulos-sobre-azul.md)
- Técnica: [TECH-M127-formas-papel-familias-geometricas.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M127-formas-papel-familias-geometricas.md)
- Princípio: [PRINCIPIO-M127-uma-familia-de-forma-por-secao.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M127-uma-familia-de-forma-por-secao.md)

Aplicação original: famílias geométricas originais mapeadas a naipes/seções da gravação sobre um campo de cor único, com acento de escala nas viradas e tutti de famílias só no fim. Não copiar sequências de formas/cores de Fischinger nem cartões MGM/Technicolor. Isto é referência de pesquisa para o motor (teste/validação de capacidade de visualizer de formas por seção), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (383,08 s, com cartão inicial e "THE END"), sistema visual distinto e canônico no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (derivado .ogv com pillarbox, cores não-originais, sincronismo fino não afirmado, sem escuta).

## Registro da passagem integral

Chrome/Xvfb (display :98, porta 8918), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Primeira passagem com o .ogv da cópia terminou com `ended=true` e posição final 383,448 s, mas as capturas saíram com a área do vídeo preta no Chrome/Xvfb; a passagem foi refeita com transcodificação local .ogv→.mp4 da mesma cópia (`M127-passagem.mp4`, 32.759.601 bytes, 383,445 s; inventário e métricas permanecem os do .ogv), e a tentativa original ficou preservada nas evidências de staging (`capturas-passagem-integral-M127-ogv-tela-preta.jpg` e log correspondente). Passagem válida: início wall 2026-12-14T01:50:55.758Z, fim wall 2026-12-14T01:57:20.053Z (UTC); duração reportada 383.445 s, posição final 383.445 s, `ended=true`; 384 amostras de posição; eventos: play a t=0, playing a t=0, pause a t=383.445 s, ended a t=383.445 s; capturas x11grab nos tempos de parede programados (8; 53; 98; 143; 188; 233; 278; 323; 368 s) montadas em `capturas-passagem-integral-M127.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM pode alongar a parede em relação à duração do vídeo; isso não é inspeção humana contínua de todos os frames.
