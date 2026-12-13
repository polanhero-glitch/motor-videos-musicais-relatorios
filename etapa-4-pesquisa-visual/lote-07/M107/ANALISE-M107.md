# M107 — John Whitney, *Permutations* (1968)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: sistema generativo sofisticado com regra harmônica explícita e custo de reprodução trivial, distinto de som gráfico (M067/M068), demoscene (M069), silhueta (M070), agentes (M087) e palavra que orbita (M088). Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps (nascimento da figura e esfera), inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Permutations* (1968), John Whitney Sr.; programa de Jack Citron (IBM Los Angeles Scientific Center), IBM System/360 com display IBM 2250, filmado no Health Sciences Computing Facility da UCLA e colorido por optical printer, nas fontes consultadas; música associada a Balachander/Balachandra (grafias variam entre Canyon Cinema e BAMPFA; tabla/percussão) — atribuição da literatura, sem escuta. 16 mm, cor, som, ~8 min nas fontes; copyright não publicado de 1968 em nome de John Whitney nas fontes consultadas.
- Fonte legítima com download oferecido: https://archive.org/details/john-whitney-permutations-1968 — item "John Whitney - Permutations (1968)", publicado no archive.org em 2022-07-06, uploader declarado na API `hawenkenikezo85544@gmail.com` (a busca exibia outro nome de exibição; divergência declarada, vale o metadado). Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: arquivo original do item, 42.018.425 bytes, 512×480, 29,97 fps, 473,71 s, SHA-256 `60f99c3262403fd1c9c669daa1f25c92784d8e330429e341614b428e6ba9ca63`. A cópia inclui aviso FBI e logo Pyramid (~6–27 s) e créditos finais (~456–473,7 s), fora da obra; a obra ocupa ~29–456 s, com título silabado "per-mu-ta-tion-s" (~29–35 s) visível no contato.
- Licença: nenhuma licença declarada no item. Download oferecido não é licença; análise interna, sem redistribuição.
- Popularidade: não verificável a partir do item consultado; qualidade e popularidade separadas.

## Método

Pipeline do lote (decode integral, diff/luma/saturação, cortes candidatos, grupos de sensibilidade, blocos de 5 s, envelope RMS/onsets). Folhas inspecionadas visualmente: contato 1 fps integral (474 thumbs) e densas a 2 fps de 40–55 s e 405–420 s, em `~/workspace/motor-validacao/etapa-4-lote7/evidencias/M107/`. Áudio `muted`: sem escuta, sem sincronismo fino alegado. Inventário computacional ≠ inspeção humana de cada frame. A regra do sistema e o número de pontos são da literatura (fontes divergem entre ~150 e 281 pontos); o observado é o comportamento ordem↔desordem.

## Inventário temporal (observado/medido)

Medição geral: 14.197 frames, diff mediano 3,26, p90 10,98, máximo 27,52; limiar de corte 24,5 → só 17 cortes candidatos (44,778 s e a virada da esfera a 409,142–417,984 s, mais 292,692/293,160 e 445,145 s); 256 grupos a diff ≥ 10 e 65 a diff ≥ 18 são a respiração do sistema, não montagem. Luma médio 17,0 (fundo preto), saturação média 57,7%, RGB médio [16,1; 14,9; 20,1]. Envelope: RMS mediano 0,0467, p95 0,1289, máximo 0,2101, silêncio 11,4%, 58 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas:

- **0–27 s** — preto, aviso FBI e logo Pyramid (fora da obra; luma dos blocos 5–15 s = 130–152 por causa dos cartões).
- **29–40 s** — título silabado e primeiros anéis de pontos sobre preto (36–39 s no contato).
- **40–55 s** — nascimento da figura (densa 40–55 s): ponto isolado (40 s), par de anéis (40,5 s), estrela de 6 pontas (41 s), trevo (41,5 s), nuvem (42 s), flor de 4 pétalas pontilhadas (43,5 s), campo azul denso cheio (45 s em diante). Corte medido a 44,778 s marca a entrada no campo denso.
- **45–104 s** — campo azul/violeta denso e saturado (saturação dos blocos 45–70 s = 81–82,5%, diff mediano 7,5–10,0), figuras multilobadas emergindo e dissolvendo (flor a ~68–71 s, anéis a 72–104 s).
- **105–127 s** — quase preto, anéis finos claros (luma 3,0–4,9, diff mediano 0,12–1,9): respiro do sistema.
- **128–155 s** — linhas verdes tecendo dentro de anel (contato 128–155 s), regime de "cordas" em vez de poeira.
- **156–275 s** — anéis vermelhos/dourados finos, flores ocasionais (196–203 s), retorno breve ao azul denso (229–233 s), elipses inclinadas e anéis concêntricos coloridos (252–275 s); blocos escuros (luma 5,5–11,8) com saturação 38–67%.
- **276–299 s** — quase preto (diff mediano 0,03–0,06 a 275–290 s), depois anéis dourados concêntricos crescendo (290–298 s; cortes a 292,692/293,160 s).
- **300–404 s** — elipses multicoloridas em fila, como órbitas inclinadas de excentricidade variável (rosa, verde, azul, vermelho), pseudo-3D por projeção; faixa azul de fundo a ~336–343 s no contato.
- **405–431 s** — esfera de meridianos dourados (densa 405–420 s): elipse fina (405 s) abre em círculo, meridianos se multiplicam e a esfera gira/respira (408–420 s), depois se desfaz; é o trecho de maior diff mediano (13,4–13,9 nos blocos 410–420 s) e concentra 13 dos 17 cortes candidatos — a "virada" mais brusca da obra, ainda sem corte de montagem.
- **432–456 s** — campo azul com formas verdes/vermelhas (435–443 s), flores de pontos e dissolução final (444–455 s; corte a 445,145 s).
- **456–473,7 s** — créditos finais sobre preto (fora da obra).

Hipótese (não observação): a correspondência entre razões numéricas específicas e figuras específicas vem da literatura do sistema; desta cópia observa-se o comportamento (figura quando há concordância, poeira quando não), não a fórmula.

## Técnica/visual

Sistema: cada ponto orbita o centro em taxa/direção próprias segundo progressão harmônica; razões simples entre taxas formam figuras multilobadas legíveis, razões complexas viram poeira — ordem e desordem sem nenhum corte, só mudando o parâmetro. Regimes por seção (cor, densidade, projeção elíptica/esférica) evitam que a regra única enjoe em ~7 minutos de obra. Custo de reprodução no motor: trivial (pontos), sofisticação na curva do parâmetro de consonância. Distinto no corpus: não é som desenhado (McLaren), não é agente com comportamento (Larry Cuba), não é palavra orbitando (M088) — é harmonia como geometria.

## Leitura humanizada

É o visualizer mais "musical" do corpus sem ilustrar música nenhuma: o olho sente consonância e dissonância como forma e névoa, e a esfera dourada de 405–431 s chega como resolução depois de minutos de órbitas. O título silabado já avisa o jogo — permutar é o assunto. Para MPB de harmonia rica, é a matriz perfeita de visualizer que acompanha tensão/resolução de verdade, em vez de pulsar no beat.

## Transferência (sem copiar)

- Estilo: [STYLE-M107-pontos-em-progressao-harmonica.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M107-pontos-em-progressao-harmonica.md)
- Técnica: [TECH-M107-taxas-inteiras-ordem-desordem.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M107-taxas-inteiras-ordem-desordem.md)
- Princípio: [PRINCIPIO-M107-harmonia-que-se-ve.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M107-harmonia-que-se-ve.md)

Aplicação original: pontos (ou, com parcimônia, letras) orbitando em taxas ligadas aos graus do acorde, parâmetro global de ordem seguindo a progressão harmônica real da faixa, figura fechando só na resolução, regimes de cor/densidade por seção. Não copiar padrões, paleta, título nem música de Whitney. Referência de pesquisa para o motor (capacidade generativa de baixo custo), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (~29–456 s dentro de 473,71 s com cartões/créditos declarados), sistema generativo distinto no corpus, evidências proporcionais ao nível profundo, limitações declaradas (divergência de uploader exibido, fórmula/nº de pontos da literatura com divergência, sem escuta, popularidade não verificável).

## Registro da passagem integral

Chrome/Xvfb (display :97, porta 8917), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-13T21:11:36.262Z, fim wall 2026-12-13T21:19:30.837Z (UTC); duração reportada 473,803 s, posição final 473,803 s, `ended=true`; 474 amostras de posição; eventos: play/playing a t=0, pause/ended a t=473,803 s; capturas x11grab programadas (8; 53; 98; 143; 188; 233; 278; 323; 368; 413; 458 s de parede) montadas em `capturas-passagem-integral-M107.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio; parede (~475 s) próxima da duração do vídeo nesta passagem; não é inspeção humana contínua de todos os frames.
