# M149 — Stan Brakhage, *Mothlight* (1963)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: essencial curto** — justificativa: obra silenciosa de sistema único (flicker de matéria orgânica sem câmera); o valor para o motor é textura/densidade/cor como ritmo, e contato integral + 2 densas cobrem o sistema sem inflar evidência. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Mothlight*, curta experimental silencioso de Stan Brakhage, 1963, 16 mm, feito sem câmera com fragmentos orgânicos (asas de mariposa, folhas, flores, sementes) entre fitas adesivas e impresso por contato, segundo as fontes consultadas (BAMPFA, Criterion, Academy Museum). Sem artista de faixa: a obra é silenciosa.
- Fonte legítima com download oferecido: https://archive.org/details/black-ice-1994 — item-coleção "Stan Brakhage: By Brakhage An Anthology Vol.1", creator declarado Stan Brakhage, data declarada do item 2000 (data da coleção/antologia, não da obra, que é 1963), publicado no archive.org em 2025-10-04 (publicdate/addeddate conferidos nos metadados, anteriores à consulta), uploader `dervishajxristos@gmail.com`, coleções short_films/moviesandfilms; autoria do upload distinta da autoria da obra. Consulta e download em 2026-12-13/14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: derivado h.264 oferecido pelo próprio item (`Mothlight (1963) .mp4`), 16.673.018 bytes, 640×480, 23,98 fps, 194,66 s, SHA-256 `301a2d1518051a3e057ee99b6b7ad97d68b4c2111cd4c1dd869fce96f98b9d59`. O arquivo Cinepack maior do item não foi baixado; conclusões valem para o derivado.
- Licença: o item declara marca de domínio público (licenseurl nos metadados), mas essa declaração do uploader não foi aceita como licença da obra de 1963; download oferecido não é licença. Uso aqui é análise interna, sem redistribuição.
- Popularidade: número de downloads do item-coleção não foi usado como medida da obra isolada; qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (195 thumbs) e densas a 2 fps de 0–15 s e 120–135 s, em `~/workspace/motor-validacao/etapa-4-lote9/evidencias/M149/`. Áudio: a cópia não tem stream de áudio e a obra é silenciosa; envelope zero é medição, nenhuma escuta é alegada e nenhum sincronismo é afirmado. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 4.668 frames decodificados, diff mediano 32,77 (o maior do lote), p90 57,44, máximo 106,44; só 124 frames quase parados e 4.474 com diff > 2 — flicker estrutural, troca de fragmento a cada poucos frames. Limiar de corte 84,45 → 18 cortes candidatos (10,550; 10,967; 15,930; 37,198; 42,410; 44,329; 46,455; 54,170; 54,879; 104,379; 108,132; 110,259; 135,947; 137,406; 153,670; 170,851; 183,028; 190,117 s), que são apenas os saltos extremos; grupos diff ≥ 10 = 440 e diff ≥ 18 = 426. Luma médio 84,0, saturação média 42,8%, RGB médio [100,1; 84,3; 67,6] — sépia/terra dominante. Envelope: RMS 0 em todas as janelas, silêncio 100%, 0 onsets — obra silenciosa, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–11 s** — fundo claro, título manuscrito "MOTH LIGHT" (~1 s) e asas/fragmentos escuros com nervuras (4–11 s, densa 0–15 s); blocos 0–10 s com diff mediano acima de 39.
- **12–28 s** — poeira e fragmentos claros, folhas verdes pontuais (21–23 s), filamentos e bordas rasgadas; luma dos blocos 15–25 s entre 82,8 e 102,7.
- **29–46 s** — campo vermelho/vinho escuro (29–35 s; bloco 35–40 s com luma 42,1, o mais escuro do miolo) e folhas verdes grandes (37–46 s).
- **47–71 s** — poeira clara e sementes (47–59 s), caules e folhas em verde/terra (60–71 s); saturação dos blocos cai de 50,3% para 32,8%.
- **72–95 s** — filamentos, raízes e estruturas vegetais densas (72–83 s, bloco 70–75 s com diff mediano 47,22), pétala roxa pontual (87 s) e emaranhados escuros (88–95 s).
- **96–119 s** — caules verticais, campos claros (100–107 s) e retorno de vermelho/roxo (108–119 s); cortes medidos a 104,379; 108,132; 110,259 s.
- **120–143 s** — roxos de pétala dominantes (121–124 s, densa 120–135 s), vermelho fechado (130 s) e folhas claras com nervuras (132–143 s); bloco 140–145 s com diff mediano 18,4, respiro relativo.
- **144–167 s** — fibras claras, vermelho de pétala (152 s), folha com nervura central (153 s) e estrutura radial (165 s).
- **168–183 s** — fragmentos escuros e filamentos em rede (168–179 s), bloco 170–175 s com diff mediano 47,09.
- **184–194,7 s** — clareamento, fragmentos esparsos, assinatura manuscrita no fim (~192 s) e preto; blocos finais com diff mediano 1,35 e 0,58.

Hipótese (não observação): leituras de "vida da mariposa" ou correspondência com música são de terceiros; a obra é silenciosa e afirma-se só densidade/cor/flicker observados. A técnica exata de fita e impressão por contato também é descrição de terceiros.

## Técnica/visual

Sistema: fragmento translúcido sem escala, troca por frame, ondas de densidade e cor como frase, título/assinatura manuscritos como únicos gráficos. O que ensina ao corpus: textura como ritmo e fundo pulsante para tipografia, distinto de papel geométrico (M127), desenho no filme de McLaren (M067/M068), pontos generativos de Whitney (M107/M108) e luz de Belson (M128); é o visualizer reduzido ao mínimo, com custo baixo e regra explícita. Atenção: flicker intenso exige dosagem por fotossensibilidade em qualquer aplicação.

## Leitura humanizada

É como olhar contra a luz através de uma asa: nada se fixa, mas a matéria respira em ondas de cor. Mesmo em silêncio, há frase — escuro, poeira, verde, roxo — porque densidade é intensidade. Para o motor, é o fundo vivo ideal sob uma palavra grande: a textura faz o ritmo e a tipografia faz o sentido.

## Transferência (sem copiar)

- Estilo: [STYLE-M149-materia-organica-contra-luz.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M149-materia-organica-contra-luz.md)
- Técnica: [TECH-M149-colagem-sem-camera-flicker.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M149-colagem-sem-camera-flicker.md)
- Princípio: [PRINCIPIO-M149-textura-e-ritmo.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M149-textura-e-ritmo.md)

Aplicação original: campo de fragmentos translúcidos próprios (folhas/flores fotografadas contra luz) com densidade/cor mapeadas a seções e envelope da gravação, palavra entrando como fragmento entre fragmentos. Não copiar a sequência de fragmentos nem o título manuscrito. Isto é referência de pesquisa para o motor (teste/validação de capacidade de textura pulsante sob tipografia), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (194,66 s, com título e assinatura), sistema visual distinto no corpus, evidências proporcionais ao nível essencial curto (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (derivado de antologia, licença declarada pelo uploader não aceita, técnica de terceiros, obra silenciosa).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :249, porta 9149), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T02:48:12.389Z, fim 2026-12-14T02:51:27.837Z, duração 194.662 s, posição final 194.662 s, ended=True, 195 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, waiting em 0.725 s, playing em 0.726 s, pause em 194.662 s, ended em 194.662 s. Houve um evento waiting breve no início (0,725 s), sem seek. Capturas periódicas da tela em `evidencias/M149/capturas-passagem-integral-M149.jpg`; log completo em `log-reproducao-integral-M149.json` e player em `player-passagem-integral-M149.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
