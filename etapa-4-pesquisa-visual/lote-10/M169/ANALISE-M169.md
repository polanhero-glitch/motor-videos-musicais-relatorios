# M169 — Floating Points, "Last Bloom" (vídeo de Hamill Industries, 2019)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: médio** — justificativa: visualizer contemporâneo de maquete/macro/timelapse com sistema claro (escala e crescimento), mas técnica de produção física pouco reproduzível no motor; esforço proporcional com contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: videoclipe oficial de "Last Bloom", Floating Points (álbum *Crush*, Ninja Tune, 2019), dirigido/produzido por Hamill Industries. Segundo créditos do upload e página do estúdio consultada: filmado em 30 dias com maquetes, braço robótico de 5 eixos, lente macro probe, lasers/LED programados, timelapses de dias e túnel final de mais de 14 m construído/impresso — descrições de terceiros, não observação do processo.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=0x0t1l7QeeY — "Floating Points - Last Bloom (Official Video)", canal oficial `Floating Points`, publicado em 2019-08-28. Consulta e download em 2026-12-14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 25.052.434 bytes, 1280×544 (2,35:1), 25 fps, 248,94 s (inventário: 248,88 s), codec h264 (formato 136+140; a primeira cópia AV1 do mesmo upload foi substituída pela h264 do mesmo upload oficial para compatibilidade do player de passagem), SHA-256 `cc37821d6feb50d067a74e105fa743bfe44a38b589f7565e17c90951891337dd`.
- Licença: nenhuma licença livre declarada no upload; download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 771.254 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (249 thumbs) e densas a 2 fps de 36–51 s e 214–229 s, em `~/workspace/motor-validacao/etapa-4-lote10/evidencias/M169/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame.

## Inventário temporal (observado/medido)

Medição geral: 6.222 frames decodificados, diff mediano 3,45, p90 11,43, máximo 149,22; 1.121 frames quase parados e 4.022 com diff > 2 — o maior movimento contínuo das cinco referências desta frente. Limiar de corte 30,59 → 24 cortes candidatos; grupos diff ≥ 10 = 150 e diff ≥ 18 = 61. Luma médio 41,0, saturação média 55,6% (a maior da frente), RGB médio [37,4; 39,9; 45,6]. Envelope: RMS mediano 0,2051, p95 0,3276, máximo 0,3990, silêncio 1,6%, 438 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–23 s** — paisagem escura de maquete sob aurora verde e depois pôr do sol vermelho (17–23 s); blocos com diff mediano ≤ 0,15 e luma 8,8–19,6.
- **24–52 s** — solo seco em macro, germinação em timelapse (densa 36–51 s): brotos, musgo, grama que toma a tela (47–52 s); blocos 30–52 s com diff mediano 9,91–15,29, crescimento acelerado.
- **53–84 s** — flora saturada em macro: folhas roxas/vermelhas, flores, caules e pinha sob luz azul/vermelha (53–84 s).
- **85–119 s** — mundo submerso azul-esverdeado com partículas e plantas aquáticas (85–107 s; saturação dos blocos 84,6–97,5%), retorno à flora escura (108–119 s).
- **120–143 s** — flores lilases e plantas carnívoras em macro com luz colorida (120–142 s), escurecimento.
- **144–170 s** — esferas-planeta de textura marmorizada/bolha sobre preto (147–162 s) que se abrem em superfície de filme de sabão colorido (163–170 s).
- **171–213 s** — rede escura de galhos/raízes com pontos de luz (171–194 s), clarão branco que toma a tela (195–200 s; bloco 195–200 s com luma 164,3) e ponto de luz em túnel orgânico (201–213 s).
- **214–239 s** — túnel geométrico azul de seção losangular que gira e se fecha em círculo (densa 214–229 s), anel azul/vermelho pulsante (225–235 s), sala escura com anel (236–239 s).
- **240–248,9 s** — título "LAST BLOOM" e créditos sobre preto.

Hipótese (não observação): maquete/robô/laser/timelapse são descrições do estúdio; afirma-se o sistema visual — macro, crescimento acelerado, escala ambígua planta↔planeta↔túnel. Correspondência capítulo↔seção da faixa não é afirmada sem escuta.

## Técnica/visual

Sistema: escala como espetáculo — o mesmo gesto de câmera macro atravessa solo, flora, água, bolha-planeta e túnel, e o crescimento em timelapse faz a planta virar paisagem e a bolha virar planeta; cor saturada (55,6% média) sobre fundo escuro e luz colorida como código de capítulo. O que ensina ao corpus: distinto do stop-motion de objetos (M147/M112) e da simulação (M168) — aqui a matéria é física e miniatura, e o truque é proximidade, não efeito digital declarado.

## Leitura humanizada

Uma flor filmada de perto o bastante vira cosmos. Para o motor, é o modelo de pegar material próprio pequeno (planta, textura, objeto do artista) e tratar com macro, timelapse e luz colorida até a escala quebrar — a letra pode morar nessa paisagem sem precisar de cenário grande.

## Custo de reprodução no motor

**Alto** na forma física (maquete, robô, 30 dias de timelapse segundo o estúdio); **médio** no sistema transferível — macro de texturas próprias, zoom contínuo com parallax, crescimento por máscara/escala, túnel geométrico e rampa de luz colorida são compositing implementável. Justificativa: o motor não filma maquete; ele simula a escala com materiais existentes.

## Transferência (sem copiar)

- Estilo: [STYLE-M169-maquete-macro-flora.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M169-maquete-macro-flora.md)
- Técnica: [TECH-M169-timelapse-macro-motion-control.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M169-timelapse-macro-motion-control.md)
- Princípio: [PRINCIPIO-M169-escala-e-o-espetaculo.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M169-escala-e-o-espetaculo.md)

Aplicação original: macro de planta/textura/objeto próprios com crescimento acelerado simulado, luz colorida por capítulo, bolha/textura como planeta e túnel final com a letra. Não copiar maquetes, planos, paleta exata nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade de escala/macro com materiais existentes), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (248,94 s), sistema visual distinto no corpus, evidências proporcionais ao nível médio (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (processo físico é descrição de terceiros; sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :169, porta 8169), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T13:30:24.021Z, fim 2026-12-14T13:37:43.620Z, duração 248.941 s, posição final 248.941 s, ended=True, 439 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 248.941 s, ended em 248.941 s. Capturas periódicas da tela em `evidencias/M169/capturas-passagem-integral-M169.jpg`; log completo em `log-reproducao-integral-M169.json` e player em `player-passagem-integral-M169.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
