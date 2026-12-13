# M092 — a-ha, "Take On Me" (1985)

**Status: ANALISADA_COMPLETA** · Território A (videoclipes/performance/narrativa) · **Nível de análise: profundo** — justificativa: rotoscopia, máscara/matte com oclusão e transição motivada foto↔desenho como enredo; é exatamente a família máscaras/recorte/oclusão/profundidade que o motor precisa aprender. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps nas duas travessias, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: segundo videoclipe de "Take On Me", a-ha, dirigido por Steve Barron, filmado em 1985 (café em Wandsworth, Londres, e estúdio, nas fontes consultadas); atriz Bunty Bailey; animação/rotoscopia de Michael Patterson (desenhos) e Candace Reckinger (mattes/direção da animação); literatura consultada declara ~3.000 frames rotoscopados em ~16 semanas — número de produção declarado como literatura, não medido aqui.
- Fonte legítima com download oferecido: https://archive.org/details/coleccion-de-videos-musicales-de-los-80s-90s — item-coleção "Coleccion de videos musicales de los 80s 90s", publicado no archive.org em 2022-02-17, uploader `scancanul@gmail.com`; arquivo individual do clipe dentro do item ("A-Ha - Take On Me (Official Video).mp4"). Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: derivado h.264 oferecido pelo item, 22.753.116 bytes, 480×360, 29,97 fps, 227,13 s, SHA-256 `82fb610ffcd12cc104751a335bb0e1660b752681f174412976c046bf182ea68d`. Conclusões valem para esta cópia de baixa resolução; nitidez fina do traço não é avaliável nela.
- Licença: nenhuma licença declarada no item que cubra o clipe. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: não verificável para a obra a partir da fonte consultada (o número de visualizações visível era o da coleção inteira, não do clipe, e não é atribuído à obra); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral, diff/luma/saturação, corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s, grupos diff ≥ 10/18 em 0,25 s, blocos de 5 s, envelope RMS 0,1 s com onset = salto > 0,08 e RMS > 0,12). Folhas inspecionadas visualmente: contato 1 fps integral (227 thumbs) e densas a 2 fps de 62–77 s (entrada no desenho) e 198–213 s (retorno à foto), em `~/workspace/motor-validacao/etapa-4-lote7/evidencias/M092/`. Áudio `muted`: nenhuma escuta, nenhum sincronismo fino alegado. Inventário computacional ≠ inspeção humana de cada frame.

## Inventário temporal (observado/medido)

Medição geral: 6.807 frames, diff mediano 2,06, p90 17,63; o limiar automático (80,15 = p99,5, porque o tremor do traço mantém diff alto) só marca 32 trocas extremas, enquanto há 320 grupos a diff ≥ 10 e 237 a diff ≥ 18 — aqui diff alto é textura viva do lápis, não corte. Saturação média por bloco: ~10–18% nos trechos de grafite (0–35 s, 135–170 s) e ~39–62% nos trechos fotografados em cor (40–50 s: 39,0%; 210–220 s: 56,3–62,5%) — a métrica separa os dois mundos sozinha. Envelope: RMS mediano 0,0793, p95 0,1235, máximo 0,156, silêncio 4,2%, 0 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas:

- **0–36,8 s** — HQ a grafite: corrida de motos, rostos em close com hachura (2–14 s), velocímetro desenhado "120/140" (30 s), bandeira quadriculada (35 s). Preto no contato a ~16 s (frame escuro da transição).
- **37–62 s** — café fotografado em cor: a leitora, a HQ sobre a mesa, closes; o desenho aparece dentro da foto como página (49–55 s).
- **62–76,5 s** — primeira travessia (densa 62–77 s): a mão desenhada sai da página sobre a mesa (64,0–66,0 s), rosto desenhado pisca/sorri (66,5 s; 69–69,5 s), a mão fotografada alcança e segura a mão de papel (70,5–76,5 s), com oclusão e sombra sobre a mesa.
- **76,5–109 s** — mundo desenhado: a personagem dentro da HQ, banda desenhada tocando (92–109 s), janela/quadro desenhado dentro do desenho (103–109 s).
- **110–131 s** — banda fotografada em cor (110–119 s) alternando com café e páginas; performance dentro dos dois mundos, nunca palco neutro.
- **132–173 s** — perseguição desenhada: pilotos, corredores, rostos; grafite contínuo (saturação 9,8–17,3%).
- **174–198 s** — quarto fotografado em luz rosa/vermelha, a personagem de volta ao mundo real, espelho e janela; close desenhado intercalado (190–199 s).
- **198,5–213 s** — retorno (densa 198–213 s): corpo desenhado caindo (198,5–199 s), página da HQ com velocímetro (201,5 s), vulto meio-desenhado no quarto (203,5–205,5 s), borrões horizontais de traço materializando o corpo (205,5–212,5 s), meio-rosto grafite/foto (211 s).
- **213–227,1 s** — abraço em cor (217–220 s), capa da HQ fechando a história (221–224 s), preto final (225–227 s; luma do bloco 225–227 s = 0,2).

Hipótese (não observação): a ordem exata de produção de cada matte não é recuperável da cópia; o que se observa é o resultado — recorte com oclusão, sombra de contato e tremor de traço preservado.

## Técnica/visual

Sistema: dois mundos de matéria oposta (grafite tremendo × foto em cor difusa) e a travessia entre eles como transição motivada e enredo. Operações: rotoscopia do movimento fotografado redesenhado a lápis; máscara do elemento desenhado sobre a foto com oclusão/sombra (mão sobre a mesa, 64–76,5 s); janela de um mundo dentro do outro (página, quadro, espelho); dissolução por matéria em borrões de hachura (205,5–212,5 s). Profundidade vem de oclusão e escala, não de câmera 3D. O que ensina ao corpus: máscara/recorte/oclusão a serviço de uma fronteira dramática, distinto de lyric tipográfico, edit autoral e visualizer já cobertos.

## Leitura humanizada

A história é simples e o truque é a história: ela lê, ele sai da página, ela entra, eles fogem, ele volta para ela atravessando a parede do quarto. Cada troca de matéria custa esforço visível — tocar a mão de papel, puxar, lutar meio-desenhado — e é esse custo que emociona, não a novidade técnica isolada. O tremor do lápis mantém o mundo desenhado frágil: ele pode se apagar a qualquer momento, e quase se apaga. Para o motor, a lição é que transição boa é acontecimento, não efeito entre cenas.

## Transferência (sem copiar)

- Estilo: [STYLE-M092-lapis-que-respira.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M092-lapis-que-respira.md)
- Técnica: [TECH-M092-rotoscopia-mascara-e-travessia.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M092-rotoscopia-mascara-e-travessia.md)
- Princípio: [PRINCIPIO-M092-atravessar-o-desenho.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M092-atravessar-o-desenho.md)

Aplicação original: redesenhar só o elemento que atravessa (mão, rosto, cantor, palavra-objeto) sobre foto real, com oclusão, sombra de contato e tremor de traço a 12–15 desenhos/s sobre movimento real, travessia completa no refrão e retorno no fim. Não copiar personagens, HQ de corrida, café, figurino nem gravação. Referência de pesquisa para o motor (capacidade de máscara/oclusão/transição motivada), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (227,13 s), sistema de máscara/travessia distinto no corpus, evidências proporcionais ao nível profundo, limitações declaradas (cópia 480×360 de item-coleção, números de produção da literatura, sem escuta, popularidade da obra não verificável na fonte).

## Registro da passagem integral

Chrome/Xvfb (display :97, porta 8917), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-13T21:06:34.826Z, fim wall 2026-12-13T21:11:29.577Z (UTC); duração reportada 227,184 s, posição final 227,184 s, `ended=true`; 294 amostras de posição; eventos: play/playing a t=0, pause/ended a t=227,184 s; capturas x11grab programadas (8; 53; 98; 143; 188; 233; 278 s de parede) montadas em `capturas-passagem-integral-M092.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM alongou a parede (~295 s para 227 s de vídeo); não é inspeção humana contínua de todos os frames.
