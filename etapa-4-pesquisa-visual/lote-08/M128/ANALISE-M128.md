# M128 — Jordan Belson, *Allures* (1961)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: intermediário** — justificativa: sistema de luz/projeção transferível (orbe central, flash de campo, mandala de pontos), mas de vocabulário mais repetitivo que M127/M129; análise focada nos regimes de luz, sem inflar seção a seção. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Allures*, Jordan Belson, 1961, 16 mm cor e som; trilha de Henry Jacobs e Jordan Belson e imagens de interferência dos Vortex Concerts (1959–1960) declaradas na descrição do item. A descrição cita Belson: a obra se moveria "da matéria ao espírito" — declaração do autor citada como tal, não observação própria.
- Fonte legítima com download oferecido: https://archive.org/details/allures_JordanBelson1961 — item "Allures", creator declarado "Belson, Jordan", data declarada 1961, publicado no archive.org em 2017-04-13 (publicdate/addeddate conferidos nos metadados: 2017-04-13 19:58:41, anterior à consulta), uploader `mpmolyneaux@gmail.com`, coleções educationalfilms/ephemera; autoria do upload distinta da autoria da obra. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: derivado h.264 oferecido pelo próprio item (`allures_JordanBelson1961.mp4`), 45.320.623 bytes, 640×360 com pillarbox preto (imagem útil 4:3), 24,0 fps, 436,92 s, SHA-256 `601fbfc9e4997d80e0acc74fc186267c2246b6007f1c79abe91f37b0b31ca82d`. Há leader de claquete no início (0–7 s) e cartão Janus Films no fim (430–432 s), fora da obra; o .mov original do item (4.331.263.423 bytes) não foi baixado. Conclusões valem para o derivado.
- Licença: nenhuma licença livre declarada no item. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: o item registrava 13.221 downloads no archive.org na consulta de 2026-12-13 (número público do item); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (437 thumbs) e densas a 2 fps de 160–175 s e 385–400 s, em `~/workspace/motor-validacao/etapa-4-lote8/evidencias/M128/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 10.486 frames decodificados, diff mediano 3,38, p90 13,84, máximo 133,94; só 204 frames quase parados e 7.757 com diff > 2. Limiar de corte altíssimo (90,94) → 18 cortes candidatos, 17 deles concentrados entre 163,625 e 177,208 s: são flashes de campo inteiro, não cortes de montagem. Grupos diff ≥ 10 = 239 e diff ≥ 18 = 154. Luma médio 72,6, saturação média 43,2%, RGB médio [100,2; 51,2; 66,3] — vermelho dominante. Envelope: RMS mediano 0,0331, p95 0,0727, máximo 0,1058, silêncio 22,5%, 0 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–19 s** — leader de claquete (0–7 s, fora da obra), campos de cor lisos ciano/branco (8–18 s) e início do campo vermelho com pontos (19 s). Corte medido a 18,5 s.
- **19–60 s** — campo vermelho/magenta com espirais brancas girando (26–28 s, 38 s, 48–51 s), círculo vazado (24 s), orbe branco isolado (35 s) e rosetas pontilhadas surgindo (60 s).
- **60–120 s** — rosetas/mandalas claras sobre fundo escuro (60–77 s; blocos 70–80 s com diff mediano 17,4–18,2), retorno ao campo vermelho com linhas verticais e pontos (78–119 s) e traços como chuva de luz (110–119 s).
- **120–180 s** — orbe central que muda de cor e de tamanho sobre campos que trocam em flash — rosa, amarelo, verde, vermelho, azul, branco (128–177 s; densa 160–175 s mostra o orbe branco, depois escuro, depois rosa/roxo sobre campos alternados, com o campo vermelho "apagando" o orbe em 167,5–169,5 s). Blocos 120–130 s e 165–175 s têm os maiores diff medianos da obra (59,59 e 44,86) por causa dos flashes.
- **180–260 s** — campo vermelho sustentado com traços finos (180–219 s; saturação dos blocos 185–215 s entre 76,9 e 79,3%), depois feixes de pontos/linhas radiais sobre fundo escuro (220–259 s).
- **260–385 s** — mandalas de pontos e linhas em simetria radial, girando e pulsando, do desenho fino (260–310 s) ao anel denso magenta (311–383 s). Diff mediano dos blocos entre 2,46 e 6,42 — regime estável.
- **385–436,9 s** — explosão/dissolução: anel de luz que vira núcleo branco desfocado (385–391 s), nuvens de luz sem contorno (391–410 s, densa 385–400 s), orbes difusos finais (410–430 s), cartão Janus Films (430–432 s) e preto com resíduo de filme (433–436,9 s).

Hipótese (não observação): o arco "matéria→espírito" é declaração do autor citada na descrição do item; o que se observa é a perda progressiva de contorno (espiral definida → orbe → mandala → luz difusa). O processo fotográfico exato (interferência, múltiplas exposições) não é separável nesta cópia.

## Técnica/visual

Sistema: luz como matéria em três regimes — campo de cor com espiral/roseta, orbe central com flash de campo, mandala radial de pontos — e dissolução final em luz sem forma. Não há objetos, personagens nem texto na obra. O que ensina ao corpus: visualizer de projeção/luz, distinto das formas de papel de Fischinger (M127, nesta frente), dos pontos generativos de Whitney (M107/M108) e do objeto CGI (M129, nesta frente); os três regimes são baratos de reproduzir, com a ressalva de parcimônia no flash de campo inteiro.

## Leitura humanizada

É o filme mais "cósmico" da frente: um orbe que pisca como um sol nascendo e morrendo várias vezes, cercado por mandalas que parecem tanto átomos quanto galáxias — a descrição do item usa exatamente essa imagem, e as folhas a confirmam visualmente. O fim em luz desfocada (391–430 s) é um clímax por dissolução, não por acúmulo. Para o motor, é o modelo de visualizer contemplativo: centro fixo, cor que respira, forma que se perde.

## Transferência (sem copiar)

- Estilo: [STYLE-M128-luz-orbital-vermelha.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M128-luz-orbital-vermelha.md)
- Técnica: [TECH-M128-orb-flash-campo-de-cor.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M128-orb-flash-campo-de-cor.md)
- Princípio: [PRINCIPIO-M128-materia-virando-espirito.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M128-materia-virando-espirito.md)

Aplicação original: foco de luz desenhado pelo motor que respira por seção, anéis de pontos gerados ao redor, flash de cor só nas viradas e dissolução da forma em luz no refrão final. Não copiar sequências/mandalas de Belson nem leader/cartões da cópia. Isto é referência de pesquisa para o motor (teste/validação de capacidade de visualizer de luz e dissolução), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (19–430 s de obra dentro de 436,92 s com leader/cartão), sistema visual distinto no corpus, evidências proporcionais ao nível intermediário (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (derivado com pillarbox e leader, processo fotográfico inseparável, sem escuta).

## Registro da passagem integral

Chrome/Xvfb (display :98, porta 8918), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-14T01:32:41.860Z, fim wall 2026-12-14T01:39:59.777Z (UTC); duração reportada 436.917 s, posição final 436.917 s, `ended=true`; 437 amostras de posição; eventos: play a t=0, playing a t=0, pause a t=436.917 s, ended a t=436.917 s; capturas x11grab nos tempos de parede programados (8; 53; 98; 143; 188; 233; 278; 323; 368; 413 s) montadas em `capturas-passagem-integral-M128.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM pode alongar a parede em relação à duração do vídeo; isso não é inspeção humana contínua de todos os frames.
