# M168 — Max Cooper, "Order From Chaos" (vídeo de Maxime Causeret, 2016)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: visualizer generativo contemporâneo de simulação biológica (emergência) ausente no corpus D, que tinha generativo histórico (Whitney M107/M108, Cuba M087) e objeto único (M129); sistema de regras locais gerando forma é núcleo transferível ao motor. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: videoclipe oficial de "Order From Chaos", Max Cooper (álbum *Emergence*, 2016), vídeo de Maxime Causeret. Segundo a descrição do upload oficial e entrevista do realizador consultada, sistemas dinâmicos em Houdini (fluido 2D, advecção, ondulações) exploram emergência: gotas, células, colônias, competição, flocking e padrões de reação-difusão — descrições de terceiros, não observação própria do processo.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=_7wKjTf_RlI — "Max Cooper - Order From Chaos (official video by Maxime Causeret)", canal oficial `Max Cooper`, publicado em 2016-12-21. Consulta e download em 2026-12-14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 54.533.625 bytes, 1280×720, 25 fps, 258,37 s (inventário: 258,32 s), codec h264 (formato 136+140; a primeira cópia AV1 do mesmo upload foi substituída pela h264 do mesmo upload oficial para compatibilidade do player de passagem), SHA-256 `d347495947918bda58e0997292a38dab636cfaff5e2a6a66a0362b51df7da818`.
- Licença: nenhuma licença livre declarada no upload; download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 3.280.703 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (258 thumbs) e densas a 2 fps de 50–65 s e 176–191 s, em `~/workspace/motor-validacao/etapa-4-lote10/evidencias/M168/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição (o próprio realizador declara, em entrevista, não ter usado a música como entrada direta — registrado como declaração de terceiro). Inventário computacional de todos os frames ≠ inspeção humana de cada frame.

## Inventário temporal (observado/medido)

Medição geral: 6.458 frames decodificados, diff mediano 2,13, p90 6,39, máximo 69,73; 1.067 frames quase parados e 3.550 com diff > 2 — movimento contínuo de simulação. Limiar de corte 22,16 → 14 cortes candidatos (31,52; 41,36; 50,44; 62,56; 76,40; 95,32; 103,92; 114,72; 130,08; 151,76; 165,60; 167,48; 168,12; 208,72 s) — capítulos de sistema, não cortes de montagem. Grupos diff ≥ 10 = 49 e diff ≥ 18 = 22. Luma médio 37,1 (preto dominante), saturação média 25,9%, RGB médio [32,8; 37,2; 41,3]. Envelope: RMS mediano 0,2058, p95 0,3965, máximo 0,4955, silêncio 7,7%, 274 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–31 s** — campo de anéis/gotas coloridas sobre preto que adensa em emaranhado de linhas (12–31 s); blocos 25–30 s com diff mediano 6,19.
- **32–49 s** — massas celulares de linhas neon que crescem e se multiplicam (32–47 s), textura que toma a tela (48–49 s).
- **50–62 s** — células redondas se separando e se fundindo (densa 50–65 s): muitas esferas (50–53 s), poucas grandes (54–56 s), colônia de círculos coloridos com núcleos azuis (57–62 s).
- **63–88 s** — campo roxo de bastonetes com célula viajante (63–75 s), esfera-colônia com espinhos que se fecha em membrana (76–88 s).
- **89–114 s** — mancha azul que se espalha (89–94 s), anel de reação-difusão com centro preto (95–103 s), fragmentos coloridos dispersos (104–114 s).
- **115–151 s** — capim neon com flores-espora (115–129 s), textura rosa/azul de reação-difusão tomando a tela (130–151 s; bloco 130–135 s com diff mediano 7,63 e saturação 63,9%).
- **152–175 s** — colônia que cresce até virar massa (152–165 s), campo de pontos vermelhos/verdes que se dispersa (166–175 s; bloco 165–170 s com diff mediano 17,18, o maior da obra — virada de sistema).
- **176–208 s** — criaturas tipo água-viva de linhas nadando em fluxo desenhado (176–191 s, densa), rede de nós e fios (189–200 s), feixe de linhas coloridas (201–208 s).
- **209–241 s** — fios verticais que se desfazem em planta/flores pequenas sobre preto (209–241 s), esvaziamento.
- **242–258,4 s** — créditos sobre fundo claro que clareia até branco (242–258 s; blocos 245–258 s com luma ~209 e diff ~0).

Hipótese (não observação): nomes dos sistemas (reação-difusão, flocking, endossimbiose) vêm da descrição/entrevista; afirma-se o comportamento visual observado — regras locais, capítulos de sistema, forma que emerge e se dissolve. Correspondência capítulo↔seção da faixa não é afirmada sem escuta.

## Técnica/visual

Sistema: simulação como dramaturgia — cada capítulo é um sistema dinâmico (anéis, células, colônia, membrana, reação-difusão, criaturas de fluxo, planta) sobre preto, com cor neon como código de espécie/energia e transições por troca de regra, não por corte narrativo. O que ensina ao corpus: distinto do campo de agentes de Cuba (M087) e das taxas harmônicas de Whitney (M107) — aqui a forma biológica emerge de interação local e a evolução é o enredo, modelo direto de visualizer generativo contemporâneo.

## Leitura humanizada

Nada é desenhado pronto: tudo nasce, compete, coopera e morre em capítulos. Para o motor, é o modelo de letra como organismo — a palavra como colônia de partículas que se organiza no verso e se dispersa no fim, com a regra fazendo o trabalho que o keyframe faria.

## Custo de reprodução no motor

**Médio-alto**: partículas/agentes, reação-difusão e flocking em 2D são implementáveis em GPU/CPU com render demorado aceito; **alto** para a qualidade de simulação fluida do original (Houdini, meses de iteração segundo o realizador). Justificativa: a regra é barata, o acabamento e a direção de capítulos são o custo.

## Transferência (sem copiar)

- Estilo: [STYLE-M168-celula-neon-preto.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M168-celula-neon-preto.md)
- Técnica: [TECH-M168-simulacao-emergencia.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M168-simulacao-emergencia.md)
- Princípio: [PRINCIPIO-M168-ordem-nasce-da-regra.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M168-ordem-nasce-da-regra.md)

Aplicação original: sistema de partículas/agentes próprio com capítulos por seção da canção, tipografia como colônia que emerge e se dissolve, paleta própria. Não copiar organismos, capítulos, paleta exata nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade generativa por regras locais), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (258,37 s), sistema visual distinto no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (processo é descrição de terceiros; sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :168, porta 8168), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T13:28:21.649Z, fim 2026-12-14T13:35:37.440Z, duração 258.368 s, posição final 258.368 s, ended=True, 435 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 258.368 s, ended em 258.368 s. Capturas periódicas da tela em `evidencias/M168/capturas-passagem-integral-M168.jpg`; log completo em `log-reproducao-integral-M168.json` e player em `player-passagem-integral-M168.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
