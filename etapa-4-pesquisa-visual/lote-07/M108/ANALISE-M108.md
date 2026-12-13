# M108 — James Whitney, *Lapis* (1963–1966)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: sistema procedural sofisticado (interferência de texturas de pontos em rotação) com custo de reprodução baixo no motor, distinto do irmão John (M107: taxas harmônicas) e dos demais D do corpus. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps (mandala vermelha e contração ao sol), inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Lapis* (1963–1966), James Whitney, 16 mm, cor, som, ~10 min nas fontes consultadas; placas de pontos desenhadas à mão fotografadas com motion control analógico mecânico desenvolvido pelo irmão John Whitney, sobreposição de múltiplos ângulos; fontes de programação associam a trilha a raga de Ravi Shankar (atribuição com cautela, sem escuta). Copyright não publicado de 1966 nas fontes consultadas; restauração de 2018 (Whitney Editions LLC) existe nas fontes, sem afirmar que esta cópia seja ela.
- Fonte legítima com download oferecido: https://archive.org/details/1966LAPISJAMESWHITNEYR — item "1966, James Whitney, Lapis HD", creator James Whitney, data 1966, publicado no archive.org em 2018-11-05, uploader declarado na API `info@alibros.eu` (a busca exibia outro nome; divergência declarada). Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: derivado Ogg/Theora oferecido pelo próprio item (39.523.550 bytes), 532×300, 25 fps, 557,84 s, SHA-256 `1aff1c53f37eabedbe43dd2600450e47faa84f74aab137a72c28e2e75faea928` — não o original de 853.774.491 bytes do item; cópia declarada não-master. A cópia inclui leader de transferência com barras/artefatos (~0–17 s) e trailer com círculos/brancos (~498–557,8 s), fora da obra; a obra ocupa ~18–498 s. Aspecto e cor são os do derivado.
- Licença: nenhuma licença declarada no item. Download oferecido não é licença; análise interna, sem redistribuição.
- Popularidade: a busca exibia "1,335 Views" no item em 2026-12-13 — número do item, registrado como tal, não como medida da obra; qualidade e popularidade separadas.

## Método

Pipeline do lote (decode integral, diff/luma/saturação, cortes candidatos, grupos de sensibilidade, blocos de 5 s, envelope RMS/onsets). Folhas inspecionadas visualmente: contato 1 fps integral (558 thumbs) e densas a 2 fps de 92–107 s e 428–443 s, em `~/workspace/motor-validacao/etapa-4-lote7/evidencias/M108/`. Áudio `muted`: sem escuta, sem sincronismo fino alegado. Inventário computacional ≠ inspeção humana de cada frame. O aparato (placas + motion control) é contexto da literatura; o observado é interferência/pulso/contração.

## Inventário temporal (observado/medido)

Medição geral: 13.946 frames, diff mediano 1,69, p90 6,35, máximo 64,19; limiar de corte 19,22 → 20 cortes candidatos, quase todos em leader/trailer (6,92; 8,36; 9,56; 504,12–505,92; 551,72–556,92 s) e viradas de cor (72,68–79,04; 106,04; 145,48; 486,76 s); 85 grupos a diff ≥ 10, 23 a diff ≥ 18. Luma médio 75,4 e saturação 39,4% incluem o branco do leader/título; por seção, o verde fica em luma ~25–49 e saturação ~42–70%. Envelope: RMS mediano 0,0445, p95 0,0663, máximo 0,1086, silêncio 8,6%, 0 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas:

- **0–17 s** — leader de transferência: preto, barras de cor e artefatos (fora da obra).
- **18–90 s** — campo branco (luma 176–188 nos blocos 20–40 s) que ganha anel de poeira de pontos, engrossando e escurecendo (36–71 s), com virada e clarões a 72–79 s (cortes medidos) e anel cinza/rosa se reorganizando (80–90 s).
- **92–119 s** — mandala vermelha/laranja densa e pulsante (densa 92–107 s: anéis concêntricos acendem no centro a 94; 96; 98,5; 100; 101; 103,5; 105; 106,5 s; saturação dos blocos 90–115 s = 46,7–54,9%, diff mediano 4,8–7,3, o trecho mais agitado da obra).
- **120–142 s** — branco de novo (luma ~180–184) com o título "lapis" se formando de pontos dourados (~128–142 s no contato) — tipografia feita da própria textura.
- **143–177 s** — dourado pontilhado que dissolve em brilho quente (corte a 145,48 s; diff mediano 9,83 no bloco 145–150 s, depois acalmando a 0,64–0,88).
- **178–263 s** — verde-água profundo: anéis e flores de pontos se reorganizando sem corte (saturação 54–62%, luma 25–48), centro pulsante.
- **264–359 s** — anéis concêntricos verdes cada vez mais definidos e estáveis (diff mediano ~1,5–2,3), mandala "respirando" em ciclos longos.
- **360–427 s** — anéis verdes luminosos com centro escuro, quase olho/anel de eclipse (saturação 59,8–70,4%, luma 43–59), contração gradual.
- **428–467 s** — contração ao sol (densa 428–443 s): o anel verde vira disco dourado pequeno com centro preto (428–430,5 s) e fica quase parado no escuro (diff mediano 0,10–0,25 nos blocos 430–465 s, o trecho mais parado da obra), depois ganha raios de flor dourada (456–467 s).
- **468–498 s** — flor de luz ciano/azul se abrindo e fechando em anel (corte a 486,76 s), fechamento da obra.
- **498–557,8 s** — trailer de transferência: círculos pretos/brancos, brancos estourados e barras de cor (fora da obra).

Hipótese (não observação): quantas placas/camadas e quais velocidades exatas geram cada padrão não é recuperável do derivado; observa-se interferência de texturas em rotação, não a receita.

## Técnica/visual

Sistema: complexidade por interferência — a mesma textura de pontos sobreposta em rotações/posições ligeiramente diferentes gera anéis, flores e pulsos que nenhum desenho isolado contém (moiré dirigido). Uma cor por grande seção, metamorfose contínua sem corte, título formado pela própria textura e contração final a um sol quase parado como pontuação. Custo no motor: baixo (composição de 2–4 camadas de textura real granulada em rotações opostas lentas, máscara radial, cor por seção); risco principal é aliasing do moiré em 1080×1920. Distinto de M107 (taxas harmônicas de pontos individuais) e dos D anteriores (som gráfico, demoscene, silhueta, agentes, palavra orbital, capa orbital, Tarantella).

## Leitura humanizada

É o visualizer de respiração do corpus: nada acontece "de repente" por oito minutos, e mesmo assim nunca é a mesma imagem — o centro pulsa, a cor troca de estação, a mandala contrai até virar um solzinho no escuro e fica lá, quieto, antes da flor final. O título se formando de pontos no meio (128–142 s) é o único gesto de "letra", e ele nasce da matéria do filme. Para MPB meditativa e faixa longa, ensina a sustentar sem inventar cena nova a cada verso.

## Transferência (sem copiar)

- Estilo: [STYLE-M108-mandala-de-pontos.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M108-mandala-de-pontos.md)
- Técnica: [TECH-M108-sobreposicao-rotacao-de-textura.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M108-sobreposicao-rotacao-de-textura.md)
- Princípio: [PRINCIPIO-M108-complexidade-por-interferencia.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M108-complexidade-por-interferencia.md)

Aplicação original: textura real granulada (areia, água, papel, tecido) em 2–4 camadas com rotações lentas opostas e máscara radial, cor seguindo as seções, velocidade seguindo o andamento, título se formando da textura uma única vez. Não copiar mandalas, paleta, título nem trilha associada. Referência de pesquisa para o motor (capacidade procedural de baixo custo), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (~18–498 s dentro de 557,84 s com leader/trailer declarados), sistema de interferência distinto no corpus, evidências proporcionais ao nível profundo, limitações declaradas (derivado .ogv não-master, divergência de uploader exibido, aparato da literatura, sem escuta).

## Registro da passagem integral

Chrome/Xvfb (display :97, porta 8917), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador; o derivado .ogv reproduziu integralmente no Chrome. Início wall 2026-12-13T22:13:25.012Z, fim wall 2026-12-13T22:22:43.481Z (UTC); duração reportada 557,891 s, posição final 557,891 s, `ended=true`; 558 amostras de posição; eventos: play/playing a t=0, pause/ended a t=557,891 s; capturas x11grab programadas (8; 53; 98; 143; 188; 233; 278; 323; 368; 413; 458; 503; 548 s de parede) montadas em `capturas-passagem-integral-M108.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio; parede (~558 s) próxima da duração do vídeo nesta passagem; não é inspeção humana contínua de todos os frames.
