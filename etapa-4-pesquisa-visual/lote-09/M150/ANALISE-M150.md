# M150 — Radiohead, "House of Cards" (2008, dir. James Frost)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: visualizer de captura de dados canônico ausente no corpus — retrato e paisagem como nuvem de pontos com câmera virtual e dissolução; sistema diretamente transferível a retrato/tipografia de pontos no motor. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: videoclipe de "House of Cards", Radiohead (álbum *In Rainbows*), dirigido por James Frost e lançado em 2008, feito sem câmeras nem luzes convencionais, com tecnologias de plotagem 3D (LIDAR e luz estruturada) segundo a descrição do upload oficial e as fontes consultadas. James Frost também co-dirige M132 deste lote; os sistemas são opostos e isso ficou registrado. Os dados de captura foram liberados pelos autores sob Creative Commons BY-NC-SA 3.0 segundo as fontes — isso vale para os dados, não automaticamente para o clipe.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=8nTFjVm9sTQ — "Radiohead - House of Cards", canal oficial `Radiohead`, publicado em 2008-07-13. Uploader é o canal do artista. Consulta e download em 2026-12-13/14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 56.002.032 bytes, 1280×720, 25 fps, 273,28 s (inventário: 273,20 s), codec h264 (formato 136+140; o AV1 720p do mesmo upload devolveu HTTP 403), SHA-256 `602e97026f5fa933666f1f4a8aaa5116258d8059cd8a1fb6fe3ae46da5a040a5`.
- Licença: nenhuma licença livre declarada para o clipe no upload; a licença dos dados de captura citada por terceiros não foi tratada como licença do vídeo. Download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 53.917.303 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (273 thumbs) e densas a 2 fps de 84–99 s e 130–145 s, em `~/workspace/motor-validacao/etapa-4-lote9/evidencias/M150/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 6.830 frames decodificados, diff mediano 4,28, p90 9,43, máximo 37,52; 531 frames quase parados e 4.868 com diff > 2. Limiar de corte 25,45 → 19 cortes candidatos (47,920; 59,960; 78,600; 97,920; 102,720; 104,520; 105,200; 109,520; 119,920; 126,040; 162,840; 190,840; 193,120; 225,320; 226,400; 227,400; 228,120; 234,120; 272,280 s); grupos diff ≥ 10 = 144 e diff ≥ 18 = 67 — movimento lento e contínuo com viradas de capítulo. Luma médio 21,4 (preto dominante), saturação média 57,5%, RGB médio [12,7; 23,8; 27,7] — ciano/azul de dados sobre preto. Envelope: RMS mediano 0,0924, p95 0,1180, máximo 0,1395, silêncio 1,6%, 0 onsets pelo critério do pipeline (envelope liso), sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–29 s** — rosto masculino de pontos ciano em perfil sobre preto, girando devagar e se dissolvendo nas bordas; blocos iniciais com luma 9,7–16,4.
- **30–59 s** — rosto de frente em nuvem de pontos, dissolução em partículas (38–42 s) e retorno do perfil; cortes medidos a 47,920 e 59,960 s.
- **60–73 s** — rosto feminino de pontos (60–69 s) e primeira paisagem: estrada azul com fios amarelos/vermelhos de postes (70–73 s).
- **74–129 s** — rostos em dissolução extrema, partículas escapando como fumaça (84–95 s, densa 84–99 s), mãos e perfis em camadas (96–119 s) e rosto frontal escuro (120–129 s); cortes medidos frequentes entre 78,600 e 126,040 s.
- **130–162 s** — estrada suburbana azul em perspectiva com postes e fios como linhas de pontos, câmera avançando (130–145 s, densa 130–145 s; blocos 130–150 s com diff mediano ≤ 1,19, trecho hipnótico), depois varredura lateral de rua e vegetação verde (144–162 s).
- **163–223 s** — rosto em close (163–167 s), rua em varredura com cones de luz azul (168–190 s), vista de cima circular de dados (191–192 s), paisagem lateral verde/azul (193–207 s) e festa com figuras de pontos (208–223 s). Cortes medidos a 162,840; 190,840; 193,120 s.
- **224–251 s** — perfil, mãos e corpos em camadas horizontais de varredura que se desfazem em faixas (224–251 s); blocos 225–250 s com diff mediano 5,88–13,26, os mais agitados. Cortes medidos a 225,320; 226,400; 227,400; 228,120; 234,120 s.
- **252–273,3 s** — paisagem final em leque de pontos, estrada/campo azul-esverdeado se abrindo até o fim; corte medido a 272,280 s.

Hipótese (não observação): detalhes de captura (equipamentos, locações, quem é cada rosto) são descrições de terceiros; afirma-se o sistema visual de pontos/dissolução/câmera virtual observado nas folhas. Correspondência capítulo↔seção da faixa não é afirmada sem escuta.

## Técnica/visual

Sistema: geometria amostrada como nuvem de pontos sobre preto, cor como código (ciano no retrato, azul/verde/vermelho na paisagem), dissolução por perda de partículas nas bordas e câmera virtual que orbita, avança e varre sem corpo. Alternância retrato íntimo × paisagem de dados na mesma matéria. O que ensina ao corpus: retrato e tipografia podem ser feitos da mesma amostragem que se dissolve, distinto de rosto-tela de projeção (M048), objeto cromo (M129), enxame de segmentos (M087) e mandala de pontos (M108).

## Leitura humanizada

O rosto existe só enquanto os pontos se juntam — e eles estão sempre escapando. A estrada azul tem a mesma matéria do rosto, então intimidade e subúrbio parecem o mesmo dado em escalas diferentes. Para o motor, é o modelo de letra que se dissolve: a palavra escrita em pontos e perdendo partículas no fim do verso carrega a emoção sem precisar de efeito por cima.

## Transferência (sem copiar)

- Estilo: [STYLE-M150-rosto-nuvem-de-pontos.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M150-rosto-nuvem-de-pontos.md)
- Técnica: [TECH-M150-captura-lidar-camera-virtual.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M150-captura-lidar-camera-virtual.md)
- Princípio: [PRINCIPIO-M150-dado-tambem-e-retrato.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M150-dado-tambem-e-retrato.md)

Aplicação original: amostrar retrato/lugar próprios em nuvem de pontos com profundidade estimada, letra na mesma matéria se dissolvendo nas bordas e câmera virtual orbitando. Não copiar rostos, paisagens, paleta exata nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade de retrato/tipografia em nuvem de pontos), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (273,28 s), sistema visual distinto no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (detalhes de captura de terceiros, licença dos dados ≠ licença do clipe, sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :250, porta 9150), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T02:36:58.371Z, fim 2026-12-14T02:44:10.431Z, duração 273.276 s, posição final 273.276 s, ended=True, 431 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 273.276 s, ended em 273.276 s. Capturas periódicas da tela em `evidencias/M150/capturas-passagem-integral-M150.jpg`; log completo em `log-reproducao-integral-M150.json` e player em `player-passagem-integral-M150.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
