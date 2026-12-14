# M111 — Daft Punk, "Around the World" (1997, dir. Michel Gondry)

**Status: ANALISADA_COMPLETA** · Território A (videoclipes/performance/narrativa) · **Nível de análise: profundo** — justificativa: coreografia-câmera canônica ausente no corpus, em que grupos de figurino funcionam como instrumentos sobre uma plataforma-disco; é sistema de ocupação de espaço/escala transferível ao motor, não performance de palco comum. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: videoclipe de "Around the World", Daft Punk (álbum *Homework*, 1997), dirigido por Michel Gondry e coreografado por Blanca Li nas fontes consultadas; a correspondência grupo↔instrumento é descrição de terceiros e não foi verificada por escuta.
- Fonte legítima com download oferecido: https://archive.org/details/the-work-of-director-michel-gondry — item-coleção "The Work Of Director Michel Gondry" (conteúdo do DVD Directors Label da Palm Pictures, segundo a descrição do item), publicado no archive.org em 2023-10-26 (publicdate/addeddate conferidos nos metadados: 2023-10-26 01:12:53, anterior à consulta), uploader `william@williamwilkinson.com`, coleção opensource_movies; autoria do upload distinta da autoria da obra. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: arquivo individual do clipe dentro do item (`The Work of Director Michel Gondry/Gondry Side A/Daft Punk - Around the World.mp4`, derivado h.264 do .mkv original do item), 24.948.644 bytes, 640×480, 29,97 fps, 241,41 s, SHA-256 `6bbd8d15017be16464a1b979dc020c9b2ce46c722bcc52243a6c9b98f082f07d`. O .mkv original do item (190.247.256 bytes) não foi baixado; conclusões valem para o derivado.
- Licença: nenhuma licença livre declarada no item. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: o item-coleção registrava 8.946 downloads no archive.org na consulta de 2026-12-13 (número público do item, não da obra isolada); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (241 thumbs) e densas a 2 fps de 0–15 s e 165–180 s, em `~/workspace/motor-validacao/etapa-4-lote8/evidencias/M111/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 7.235 frames decodificados, diff mediano 3,53, p90 10,29, máximo 62,44; só 261 frames quase parados e 5.303 com diff > 2 — movimento contínuo de corpos, luz e câmera. Limiar de corte 25,64 → 34 cortes candidatos; grupos diff ≥ 10 = 137 e diff ≥ 18 = 63, ou seja, muita agitação intermediária (troca de cor da parede, órbita de câmera) que não é corte. Luma médio 34,4, saturação média 65,8%, RGB médio [33,6; 28,6; 41,1] — palco escuro azulado. Envelope: RMS mediano 0,1368, p95 0,2724, máximo 0,3125, silêncio 4,0%, 384 onsets pelo critério do pipeline, com um vão sem onsets entre 159,0 e 190,6 s (trecho de envelope mais baixo), sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–4,8 s** — preto e abertura do palco: plataforma circular em anéis/degraus, parede de pontos coloridos ao fundo, grupos já posicionados (densa 0–15 s). Corte medido a 4,771 s.
- **4,8–16,3 s** — câmera orbitando perto: atletas altos de agasalho subindo/descendo escadas, nadadoras de maiô/touca em formação sobre o anel central, múmias deitadas/enroladas em primeiro plano (9–11 s), parede de pontos trocando azul→vermelho→verde.
- **16,3–35,0 s** — afastamento para o palco inteiro em vermelho (16–24 s), depois escadas e atletas em plano médio (25–34 s); cortes medidos a 16,316; 24,992; 26,760; 28,896; 30,998; 35,035 s.
- **35,0–55,0 s** — nadadoras em fileira no centro (35–39 s), esqueletos em primeiro plano (40–45 s), palco inteiro em azul (46–54 s) e nadadoras de novo em plano médio (55–59 s).
- **55,0–97,4 s** — alternância de escala: palco-objeto pequeno no preto (60–71 s), retorno em vermelho/rosa (72–76 s), robôs prateados em close (77–78 s e 81–88 s), múmias e nadadoras em rosa (89–97 s). Bloco 90–95 s tem diff mediano 8,88, dos maiores da obra.
- **97,4–137,6 s** — trecho mais escuro e azulado (luma dos blocos 100–135 s entre 22,4 e 29,4): grupos em silhueta, atletas contra parede de pontos vermelhos grandes (112–127 s) e afastamento máximo, palco como caixinha de luz no preto (128–137 s).
- **137,6–165,5 s** — robôs e grupos em plano médio (138–143 s), esqueletos/nadadoras em azul e rosa (144–156 s), palco em verde/azul (157–165 s). É o trecho do vão de onsets medido (159,0–190,6 s), sem escuta.
- **165,5–182,8 s** — múmias em fileira em primeiro plano (165–170 s, densa 165–180 s), atletas cruzando o anel (171–174 s) e corte para o topo: plataforma como mandala azul com os grupos ao redor (175–182 s).
- **182,8–225,99 s** — palco inteiro com parede de pontos em cores quentes (183–191 s), grupos em plano médio (192–200 s), novo topo/mandala (201–204 s), nadadoras e múmias em vermelho/rosa (205–215 s) e conjunto final em formação ampla (216–225 s).
- **226,0–241,4 s** — afastamento final: palco encolhendo no preto (226–233 s) e só a parede de pontos acesa, trocando de cor e apagando (234–241 s; luma do bloco 240–241 s = 2,5).

Hipótese (não observação): que cada grupo personifique um instrumento específico da faixa é descrição de terceiros; sem escuta, afirma-se só o sistema visual de grupos/anéis/gestos. Também é hipótese que o vão de onsets 159,0–190,6 s corresponda a um breakdown da faixa; o envelope mede energia, não estrutura musical.

## Técnica/visual

Sistema: plataforma-disco em anéis como partitura espacial, cinco grupos de figurino com gesto-loop próprio presos a anéis/degraus, parede de pontos como metrônomo de cor e câmera que varia escala (grupo → palco → palco-objeto → topo-mandala) em vez de montar no close. Não há tipografia nem letra na tela; a repetição do refrão é respondida com repetição de gesto e variação de cor/escala. O que ensina ao corpus: coreografia como visualizer humano, distinto de performance de palco (M002/M021/M023), objeto gigante (M091) e rotoscopia (M092); era a reserva de A registrada no lote 7 e entra agora sem repetir obra.

## Leitura humanizada

O clipe trata a música como uma máquina de dançar: ninguém é estrela, cada grupo é uma peça, e o prazer está em ver as peças se encaixarem quando a câmera afasta e o palco vira um disco girando no escuro. O topo-mandala (175–182 s) é o momento em que o sistema se revela inteiro; o fim, com só os pontos acesos apagando (234–241 s), é a máquina desligando. Para o motor, é a prova de que repetição não é pobreza quando escala e cor variam.

## Transferência (sem copiar)

- Estilo: [STYLE-M111-palco-disco-grupos-instrumento.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M111-palco-disco-grupos-instrumento.md)
- Técnica: [TECH-M111-coreografia-grupos-camera-orbital.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M111-coreografia-grupos-camera-orbital.md)
- Princípio: [PRINCIPIO-M111-cada-grupo-um-instrumento.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M111-cada-grupo-um-instrumento.md)

Aplicação original: anéis concêntricos desenhados/fotografados pelo motor, um grupo de silhuetas com gesto-loop por naipe da gravação, fundo de grade/pontos trocando de cor por seção e câmera/escala alternando grupo, conjunto e topo. Não copiar figurinos (robô, múmia, esqueleto, nadadora, atleta), plataforma, parede de pontos, rostos nem gravação do Daft Punk. Isto é referência de pesquisa para o motor (teste/validação de capacidade de coreografia por grupos e variação de escala), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (241,41 s), sistema visual distinto no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (derivado de DVD, correspondência grupo↔instrumento não verificada por escuta, sem escuta, popularidade só do item-coleção).

## Registro da passagem integral

Chrome/Xvfb (display :98, porta 8918), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-14T01:14:56.629Z, fim wall 2026-12-14T01:21:08.382Z (UTC); duração reportada 241.408 s, posição final 241.408 s, `ended=true`; 371 amostras de posição; eventos: play a t=0, playing a t=0, pause a t=241.408 s, ended a t=241.408 s; capturas x11grab nos tempos de parede programados (8; 53; 98; 143; 188; 233; 278; 323; 368 s) montadas em `capturas-passagem-integral-M111.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM pode alongar a parede em relação à duração do vídeo; isso não é inspeção humana contínua de todos os frames.
