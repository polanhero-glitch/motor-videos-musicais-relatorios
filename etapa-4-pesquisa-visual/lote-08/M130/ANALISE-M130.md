# M130 — Hy Hirsh, *Gyromorphosis* (1956)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: essencial curto** — justificativa: sistema único e legível (feixes de linhas em rotação com paleta por seção); o valor para o motor está na regra, não em desdobramento seção a seção, por isso análise mais curta com as mesmas evidências de base. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Gyromorphosis*, Hy Hirsh, 1956 — título e "by Hy Hirsh" sobrepostos às linhas em 3–14 s da própria cópia, com crédito de música a Constant visível nos créditos iniciais (14,5–20 s). Estruturas de linhas/móbiles filmadas em rotação, segundo as fontes consultadas sobre o processo de Hirsh.
- Fonte legítima com download oferecido: https://archive.org/details/1956HiHirshGyromorphosis — item "1956 Hy Hirsh Gyromorphosis", creator declarado Hy Hirsh, data declarada 1956, publicado no archive.org em 2018-07-20 (publicdate/addeddate conferidos nos metadados: 2018-07-20 22:37:01, anterior à consulta), uploader `info@alibros.eu`, coleções opensource_movies/community; autoria do upload distinta da autoria da obra. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: arquivo h.264 do item (`1956 hi hirsh gyromorphosis.mp4`), 39.844.698 bytes, 640×480, 25,0 fps, 384,32 s, SHA-256 `473938cdc0624ea131107cd2c65e53de364d16f640b381e1b507c2796241d512`. Conclusões valem para esta cópia.
- Licença: nenhuma licença livre declarada no item. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: o item registrava 817 downloads no archive.org na consulta de 2026-12-13 (número público do item); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (384 thumbs) e densas a 2 fps de 0–15 s e 145–160 s, em `~/workspace/motor-validacao/etapa-4-lote8/evidencias/M130/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 9.608 frames decodificados, diff mediano 12,07 (o maior desta frente), p90 25,72, máximo 48,29; só 207 frames quase parados e 8.910 com diff > 2. Limiar de corte 36,76 → só 12 cortes candidatos, mas grupos diff ≥ 10 = 475 e diff ≥ 18 = 284: agitação contínua de rotação, não montagem. Luma médio 33,4, saturação média 48,1%, RGB médio [51,8; 24,6; 23,8] — vermelho dominante sobre preto. Envelope: RMS mediano 0,0189, p95 0,0400, máximo 0,0682, silêncio 19,8%, 0 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–20,2 s** — preto (0–1 s), feixes de linhas ciano surgindo (1,5–3 s) e título "Gyromorphosis" + "by Hy Hirsh" sobrepostos sem parar o movimento, com a paleta virando dourada e depois vermelha (3–20 s, densa 0–15 s). Corte medido a 20,240 s.
- **20,2–82,0 s** — feixes vermelhos/dourados em rotação gerando grades, leques e espirais, com planos translúcidos atravessando (55–71 s); blocos 10–30 s têm diff mediano de 25,2–27,3, os maiores da obra. Cortes medidos a 76,800; 77,480; 82,000 s.
- **82,0–148,5 s** — estruturas de linhas em magenta/rosa e dourado (82–143 s), com saturação dos blocos 125–145 s entre 79,1 e 83,2%, a maior da obra.
- **148,5–220,0 s** — estruturas diagonais brancas como andaime atravessando o quadro sobre vermelho/preto (148–180 s, densa 145–160 s; cortes medidos a 142,240; 146,880; 147,600; 170,320; 171,720; 173,280; 174,800; 190,160 s), depois feixes mais espaçados e escuros (180–220 s; luma dos blocos 180–195 s entre 13,2 e 18,7).
- **220,0–324,0 s** — planos coloridos e estruturas em magenta/vermelho (220–299 s), torres de linhas verticais (276–299 s) e retorno a feixes densos (300–324 s).
- **324,0–384,3 s** — regime branco sobre preto, mais espaçado e lento (324–355 s; diff mediano dos blocos 325–345 s entre 1,24 e 1,98, os menores da obra), feixes finais em vermelho/rosa (355–378 s) e cartão "END" (379–382 s) antes do preto.

Hipótese (não observação): o processo exato (móbiles de linhas filmados com exposições múltiplas e filtros de cor) é descrito por terceiros; na cópia observa-se o efeito — linhas retas em rotação gerando arquitetura —, não o aparato. Nenhuma correspondência com a música de Constant é afirmada sem escuta.

## Técnica/visual

Sistema: material mínimo (linhas retas) em rotação e sobreposição, paleta por seção e título integrado ao movimento na abertura. A forma — grade, leque, andaime, torre — é efeito da rotação, nunca desenhada como objeto. O que ensina ao corpus: motion de linhas/estrutura, distinto da linha diagonal única de Eggeling (não analisado; vizinho de Richter M009), dos pontos de Whitney (M107/M108) e das formas de papel de Fischinger (M127, nesta frente); custo de reprodução baixo.

## Leitura humanizada

É como olhar um móbile de arame girando contra a luz por seis minutos — e funciona porque a sobreposição nunca repete exatamente a mesma arquitetura. O título atravessado pelas linhas (3–14 s) já ensina a regra: aqui, até a letra é estrutura. Para o motor, é a prova de que um elemento só, com velocidade e paleta variando, sustenta uma faixa inteira.

## Transferência (sem copiar)

- Estilo: [STYLE-M130-linhas-giratorias-vermelhas.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M130-linhas-giratorias-vermelhas.md)
- Técnica: [TECH-M130-mobile-linhas-rotacao-exposicao.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M130-mobile-linhas-rotacao-exposicao.md)
- Princípio: [PRINCIPIO-M130-desenho-como-estrutura-girando.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M130-desenho-como-estrutura-girando.md)

Aplicação original: feixes de linhas originais como naipes/cordas, cada um com velocidade e paleta próprias por seção, título da canção atravessado pelas linhas na abertura e uma pausa total dos feixes no refrão. Não copiar estruturas/sequências de Hirsh nem a tipografia dos créditos. Isto é referência de pesquisa para o motor (teste/validação de capacidade de motion de linhas em rotação), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (384,32 s, com créditos iniciais e "END"), sistema visual distinto no corpus, evidências proporcionais ao nível essencial curto (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (processo fotográfico inseparável, sem escuta).

## Registro da passagem integral

Chrome/Xvfb (display :98, porta 8918), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-14T01:44:12.653Z, fim wall 2026-12-14T01:50:44.082Z (UTC); duração reportada 384.341 s, posição final 384.341 s, `ended=true`; 391 amostras de posição; eventos: play a t=0, waiting a t=0, playing a t=0, pause a t=384.341 s, ended a t=384.341 s; capturas x11grab nos tempos de parede programados (8; 53; 98; 143; 188; 233; 278; 323; 368 s) montadas em `capturas-passagem-integral-M130.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM pode alongar a parede em relação à duração do vídeo; isso não é inspeção humana contínua de todos os frames.
