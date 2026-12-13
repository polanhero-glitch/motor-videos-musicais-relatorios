# M109 — Marcel Duchamp, *Anémic Cinéma* (1926)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: motion tipográfico puro, o sistema mais diretamente transferível ao núcleo tipográfico do motor (frase em espiral sobre disco giratório, alternância imagem↔texto, tempo de leitura como parâmetro). Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps (primeira frase e disco-crescente), inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Anémic Cinéma* (1926), Marcel Duchamp (assinado Rrose Sélavy), com colaboração de Man Ray e Marc Allégret nas fontes consultadas; 35 mm, P&B, silencioso, ~6 min a 22 fps (MoMA) / ~7 min em outras fontes; alterna discos ópticos/espirais (rotoreliefs) e discos com frases/trocadilhos em francês em forma espiral — contagens (dez espirais, nove frases) variam conforme a fonte e não foram recontadas frame a frame. Exibição privada em Paris em agosto de 1926 e estreia pública em 1929 via Hans Richter, nas fontes consultadas.
- Fonte legítima com download oferecido: https://archive.org/details/anemicCinema1926 — item '"Anemic Cinema" [1926]', creator Marcel Duchamp, publicado no archive.org em 2012-02-13, uploader `prof.daveed@gmail.com`, coleções short_films/moviesandfilms. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: derivado h.264 oferecido pelo item, 41.701.051 bytes, 640×480, 29,97 fps, 401,94 s, SHA-256 `3db2efcca2db0d1197b62ddf2b76be6513f57522ded5126fae76aeb00356f561`. A cópia traz cartão de título moderno (0–23 s, título diagonal a 11–23 s), discos de ~24–385 s, copyright "Rrose Sélavy 1926" (~386–395 s) e crédito de música posterior composta/executada por Donald Sosin (396–401,9 s) — trilha acrescentada, não da obra silenciosa; nenhum sincronismo é atribuído ao original.
- Licença: nenhuma licença declarada no metadado obtido. Download oferecido não é licença; análise interna, sem redistribuição.
- Popularidade: não verificável a partir do item consultado; qualidade e popularidade separadas.

## Método

Pipeline do lote (decode integral, diff/luma/saturação, cortes candidatos, grupos de sensibilidade, blocos de 5 s, envelope RMS/onsets). Folhas inspecionadas visualmente: contato 1 fps integral (402 thumbs) e densas a 2 fps de 50–65 s e 334–349 s, em `~/workspace/motor-validacao/etapa-4-lote7/evidencias/M109/`. Áudio `muted`: sem escuta; o envelope medido é o da trilha posterior da cópia. Inventário computacional ≠ inspeção humana de cada frame.

## Inventário temporal (observado/medido)

Medição geral: 12.046 frames, diff mediano 3,98, p90 12,41, máximo 122,34; limiar de corte 42,53 → 43 cortes candidatos e 429 grupos a diff ≥ 10 / 188 a diff ≥ 18 — aqui diff alto contínuo mede rotação, não montagem. Luma médio 55,8, saturação média 0,1% (P&B absoluto), RGB médio [55,8; 55,8; 55,8]. Envelope da trilha posterior: RMS mediano 0,1254, p95 0,1997, máximo 0,2793, silêncio 4,7%, 81 onsets pelo critério do pipeline, sem escuta e sem atribuir à obra.

Blocos observados nas folhas:

- **0–23 s** — cartão de título moderno, depois o título "ANÉMIC CINÉMA" diagonal girando (11–23 s): primeiro gesto tipográfico já é rotação.
- **24–56 s** — primeiro disco-espiral: anéis concêntricos excêntricos girando, efeito de avanço/recuo (diff mediano dos blocos 25–55 s = 5,0–5,6).
- **56,5–68 s** — primeiro disco-frase (densa 50–65 s): "BAINS DE GROS THÉ POUR GRAINS DE BEAUTÉ SANS TROP DE BENGUÉ" em anéis sobre o disco, palavras legíveis ao passar pelo topo; corte medido a 60,227 s é rotação, não troca de disco.
- **68–385 s** — alternância mantida disco-espiral ↔ disco-frase com fades a preto entre discos (visíveis a 335,5 s e 344,5 s na densa 334–349 s; contato 1 fps mostra o padrão inteiro). Variações observadas: frases curtas em 2 anéis no início; frases longas em 3–4 anéis depois (312–335 s, diff mediano 10,9–11,8, os blocos mais agitados); discos de anéis finos quase brancos (258–277 s, luma 78–80); disco-crescente com espiral excêntrica dentro de lua branca (336–344 s, densa) e sua variante menor (360–385 s); frase "L'ASPIRANT HABITE JAVEL ET MOI J'AVAIS L'HABITE EN SPIRALE" legível na densa a 345–348,5 s.
- **386–401,9 s** — copyright Rrose Sélavy 1926 e crédito da música posterior de Donald Sosin (fora da obra silenciosa).

Hipótese (não observação): a velocidade "certa" de projeção (fontes citam 22 fps) não é recuperável desta cópia a 29,97 fps; os tempos de leitura observados valem para esta cópia.

## Técnica/visual

Sistema: um único disco centrado sobre preto, alternando padrão óptico e frase em espiral, rotação constante, fade a preto como pontuação. A tipografia é objeto físico: orientação radial, leitura seguindo a volta, frase curta por disco, disco-imagem como respiro entre leituras. Custo no motor: trivial (texto composto em anéis sobre textura girando); o trabalho é tipografia e calibração do tempo de leitura (4–8 s por volta nesta cópia). Distinto no corpus: não é palavra que orbita sobre fundo (M088), não é lyric sincronizado (território B) — é a frase como disco, anterior a tudo isso.

## Leitura humanizada

O filme hipnotiza e faz ler ao mesmo tempo: a espiral limpa o olho, a frase chega palavra a palavra pelo topo e o trocadilho só fecha no fim da volta — ler vira gesto corporal. Cem anos depois, continua sendo a demonstração mais limpa de que tipografia em movimento não precisa de cenário, câmera nem efeito: precisa de uma frase curta, um suporte que gira e tempo para ler. Para MPB de trocadilho e refrão-frase, é matriz direta.

## Transferência (sem copiar)

- Estilo: [STYLE-M109-disco-que-hipnotiza.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M109-disco-que-hipnotiza.md)
- Técnica: [TECH-M109-tipografia-em-espiral-rotacao.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M109-tipografia-em-espiral-rotacao.md)
- Princípio: [PRINCIPIO-M109-ler-em-volta.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M109-ler-em-volta.md)

Aplicação original: verso curto em espiral sobre disco-objeto ligado à canção (vinil, prato, lua, roda), alternando com o mesmo disco sem texto, uma frase por seção, velocidade de leitura calibrada, parada final com a frase inteira legível. Não copiar frases/trocadilhos, rotoreliefs nem assinatura de Duchamp. Referência de pesquisa para o motor (núcleo tipográfico), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — discos integrais na cópia (~24–385 s dentro de 401,94 s com cartão/créditos declarados), sistema tipográfico distinto no corpus, evidências proporcionais ao nível profundo, limitações declaradas (trilha posterior, velocidade de projeção da cópia, contagens de discos da literatura com divergência, sem escuta).

## Registro da passagem integral

Chrome/Xvfb (display :97, porta 8917), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-13T22:22:51.998Z, fim wall 2026-12-13T22:29:34.964Z (UTC); duração reportada 402,448 s, posição final 402,448 s, `ended=true`; 402 amostras de posição; eventos: play/playing a t=0, pause/ended a t=402,448 s; capturas x11grab programadas (8; 53; 98; 143; 188; 233; 278; 323; 368 s de parede) montadas em `capturas-passagem-integral-M109.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio (a trilha da cópia é posterior); parede (~403 s) próxima da duração do vídeo nesta passagem; não é inspeção humana contínua de todos os frames.
