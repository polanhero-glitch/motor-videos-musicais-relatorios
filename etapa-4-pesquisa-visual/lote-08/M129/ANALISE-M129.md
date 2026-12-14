# M129 — Autechre, "Gantz Graf" (2002, vídeo de Alex Rutterford)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: intermediário** — justificativa: visualizer contemporâneo canônico de objeto único metamorfoseando; sistema claro e transferível, mas de vocabulário concentrado num só elemento, sem exigir o desdobramento de M111/M112/M127. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: vídeo de "Gantz Graf", Autechre (EP *Gantz Graf*, Warp, 2002), criado por Alex Rutterford nas fontes consultadas; lançado em DVD junto ao EP, com os vídeos de "Basscadet" e "Second Bad Vilbel" no mesmo disco, segundo as fontes consultadas.
- Fonte legítima com download oferecido: https://archive.org/details/AutechreGantzGraf — item "Autechre Gantz Graf", sem creator declarado, publicado no archive.org em 2015-05-22 (publicdate/addeddate conferidos nos metadados: 2015-05-22 11:53:43, anterior à consulta), uploader `b@yopmail.com`, coleções cdromsoftware/cd-roms/vintagesoftware; a descrição do item é só um link para a página do lançamento no Discogs. Autoria do upload distinta da autoria da obra. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: arquivo `Autechre - Gantz Graf1.mp4` do item (derivado h.264; os outros arquivos de vídeo do item têm durações de 414,0 s e 259,3 s, compatíveis com os outros vídeos do DVD, e não foram baixados), 24.998.414 bytes, 640×480, 29,97 fps, 241,98 s, SHA-256 `9ea561570b2ca7aef9a811dd3e4c0907e65c06d29912657653fe3bc5e651221f`. A identificação como o vídeo da faixa-título foi conferida visualmente nas folhas (objeto metálico único metamorfoseando no vazio, sem personagens) e pela duração compatível com os 3:59 declarados para o vídeo nas fontes consultadas. Conclusões valem para este arquivo.
- Licença: nenhuma licença livre declarada no item. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: o item registrava 1.075 downloads no archive.org na consulta de 2026-12-13 (número público do item); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (242 thumbs) e densas a 2 fps de 0–15 s e 195–210 s, em `~/workspace/motor-validacao/etapa-4-lote8/evidencias/M129/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 7.252 frames decodificados, diff mediano 4,84, p90 20,65, máximo 82,48; 992 frames quase parados e 5.047 com diff > 2. Limiar de corte 48,14 → 25 cortes candidatos (saltos de metamorfose/câmera, não montagem), 21 deles entre 15,382 e 57,891 s; grupos diff ≥ 10 = 283 e diff ≥ 18 = 206 — agitação contínua. Luma médio 22,2, saturação média 10,0% (a menor desta frente), RGB médio [21,1; 22,0; 23,5] — cromo sobre preto. Envelope: RMS mediano 0,0854, p95 0,1652, máximo 0,2346, silêncio 4,4%, 64 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–15,4 s** — preto (0–2,5 s) e nascimento do objeto: lâminas e discos metálicos se montando em tela cheia e recuando para um disco/anel legível no vazio (3–15 s, densa 0–15 s), com linhas de construção finas no fundo.
- **15,4–60,0 s** — metamorfose intensa: o aglomerado abre em leques, espirais e anéis, com mergulhos de câmera que atravessam o objeto (30–35 s, 44–47 s) e retornos ao disco compacto (50–51 s). É o trecho dos 21 cortes candidatos medidos e dos maiores diffs (82,48 a 45,179 s; 82,46 a 53,453 s).
- **60,0–120,0 s** — objeto menor e mais fragmentado: hastes, leques em X (67–69 s, 91–92 s), acentos vermelhos curtos sobre o cromo (81–83 s, 96–97 s, 103–107 s), forma de torre/estrutura (97–107 s) e novo mergulho com luz (112–114 s). Único corte candidato do trecho a 89,089 s.
- **120,0–195,0 s** — regime escuro e distante: objeto pequeno e opaco orbitando no vazio, com longos trechos de baixa luma (120–191 s), lampejos de estrutura (134–135 s, 146–147 s, 167 s) e reaproximação (192–195 s). Nenhum corte candidato medido entre 89,089 e 203,504 s.
- **195,0–242,0 s** — reexpansão: leques e anéis voltam a encher a tela (195–205 s, densa 195–210 s; cortes medidos a 203,504 e 205,339 s), colapso a um cilindro branco pequeno e distante (206–209 s), novo ciclo de abertura (210–232 s) e fecho com o objeto se desfazendo em linhas (233–242 s; corte medido a 233,534 s).

Hipótese (não observação): que a metamorfose seja sincronizada evento a evento com a faixa é a fama da obra nas fontes consultadas; sem escuta, afirma-se só a correlação grossa entre agitação visual medida e envelope, sem sincronismo fino. O processo CGI exato também não é separável nesta cópia.

## Técnica/visual

Sistema: um único objeto-organismo metálico no vazio, com estados legíveis (lâminas, disco/anel, leque, torre, cilindro), câmera orbital com mergulhos, escala extrema (tela cheia ↔ ponto distante) e um único acento de cor (vermelho) usado com raridade. Não há texto, personagem nem cenário. O que ensina ao corpus: o visualizer contemporâneo de objeto único, distinto do generativo histórico (M107/M108/M127/M128/M130) e da capa animada (M089); a complexidade está no comportamento do elemento, não na quantidade de elementos.

## Leitura humanizada

É uma escultura viva de metal que nasce, se abre como leque, vira torre, colapsa num cilindrinho perdido no escuro e volta a crescer — um ciclo de vida inteiro sem nenhum rosto. O trecho escuro e distante (120–191 s) é o risco e a virtude da obra: ela confia que o espectador espera o objeto voltar. Para o motor, é o modelo de visualizer de um elemento só, em que estados bem distintos substituem a montagem.

## Transferência (sem copiar)

- Estilo: [STYLE-M129-objeto-cromo-no-vazio.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M129-objeto-cromo-no-vazio.md)
- Técnica: [TECH-M129-morph-objeto-unico-camera.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M129-morph-objeto-unico-camera.md)
- Princípio: [PRINCIPIO-M129-nascimento-e-dissolucao-do-objeto.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M129-nascimento-e-dissolucao-do-objeto.md)

Aplicação original: um objeto-símbolo original da letra com 3–4 estados desenhados/modelados (fechado, aberto, fragmentado, colapsado), câmera orbital em duas distâncias, fundo vazio com linhas-guia e um acento de cor por seção. Não copiar o objeto de cromo de Rutterford nem a gravação do Autechre. Isto é referência de pesquisa para o motor (teste/validação de capacidade de morph de objeto único e câmera orbital), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (241,98 s), sistema visual distinto e contemporâneo no corpus, evidências proporcionais ao nível intermediário (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (arquivo identificado por duração e inspeção visual dentro de item-coleção, sincronismo fino não afirmado, sem escuta).

## Registro da passagem integral

Chrome/Xvfb (display :98, porta 8918), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-14T01:40:05.014Z, fim wall 2026-12-14T01:44:07.800Z (UTC); duração reportada 241.975 s, posição final 241.975 s, `ended=true`; 242 amostras de posição; eventos: play a t=0, playing a t=0, pause a t=241.975 s, ended a t=241.975 s; capturas x11grab nos tempos de parede programados (8; 53; 98; 143; 188; 233 s) montadas em `capturas-passagem-integral-M129.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM pode alongar a parede em relação à duração do vídeo; isso não é inspeção humana contínua de todos os frames.
