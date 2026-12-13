# M088 — daniwell feat. Hatsune Miku, “Nyanyanyanyanyanyanya!” (2010) — a palavra que orbita

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: “[Miku Hatsune] Nyanyanyanyanyanyanya! [Original Loop]”, de daniwell, data declarada 2010-07-25 (era Nico Nico Douga). Uma personagem chibi de traço simples, com orelhas de gato, fica quase imóvel no centro enquanto a palavra “Nya” se multiplica, orbita e atravessa o quadro por 3,8 min.
- Fonte direta: https://archive.org/details/niconico-sm11509720 — arquivo original oferecido pelo archive.org (“sm11509720.mp4”, 19.669.027 bytes, confere com os metadados) baixado em 2026-12-13.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 227,17 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; personagem e voz sintética envolvem direitos de terceiros — análise interna apenas, não redistribuída; evidências só folhas reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 512×384, 30 fps, H.264, 6.815 frames, SHA-256 `ba0ab36476ee45237b95ae1bfc10dbad99c6a592e1d4ee20f93d80aa75bccf48`.

## Método
Mesmo pipeline dos Lotes 1–5 (adaptação do piloto M001): todos os **6.815 frames** decodificados e medidos (decode integral em escala reduzida, aspecto preservado), contato 1 fps + 2 densas inspecionadas visualmente com timestamps, envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log. Observação separada de medição e de hipótese; sincronismo fino corte×batida não é alegado (sem escuta) — apenas co-ocorrência medida entre onsets e grupos de mudança. Inventário integral no workspace de validação; aqui vão CSV resumido, métricas, envelope e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Registro da passagem integral
Passagem integral muted no Chrome sobre Xvfb (display virtual, sem escuta): início 2026-12-13T20:13:51.521Z, fim 2026-12-13T20:17:40.040Z, duração 227.17 s, posição final 227.17 s, `ended`=true, 228 amostras a ~1/s com rate 1,0, eventos: play@0.0s, playing@0.0s, pause@227.2s, ended@227.2s. Sem seek, sem pausa intermediária. Capturas da janela em `evidencias/M088/capturas-passagem-integral-M088.jpg`; log completo em `log-reproducao-integral-M088.json`.

## Inventário temporal (observado/medido)
- Diff mediano 11,13/255 — o mais alto do recorte — com p90 18,18 e 508 grupos de mudança a diff ≥ 10 (259 a ≥ 18), mas só 25 cortes candidatos: não há corte, há movimento tipográfico contínuo em todo frame. Luma médio 224,9 (fundo creme claro), saturação média 12,9% (quase só preto sobre creme). Os blocos de 5 s são notavelmente estáveis (diff mediano 9,7–14,1 de 10 s a 220 s): o sistema não tem clímax, tem regime permanente.
- Áudio medido: RMS mediano 0,3997, p95 0,4788, máximo 0,5382, silêncio 2,4%, 275 onsets — o áudio mais alto e contínuo do recorte, compatível com loop vocal repetitivo (sem escuta, hipótese por envelope).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–9 s — gancho por transformação mínima.** A personagem surge sem as orelhas longas (0–2,5 s), elas crescem (3–3,5 s), as orelhas de gato aparecem (3,5–4 s) e ela congela na pose final (4–9 s, densa 0–16 s). Em 4 s o ícone está pronto — e nunca mais muda.
2. **9–16 s — a palavra nasce.** Os primeiros “Nya” surgem ao redor dela (9–10 s), multiplicam, ganham tamanhos e rotações variados e um círculo fino passa a pulsar ao redor do corpo (10,5–15,5 s). O sistema inteiro está apresentado aos 16 s.
3. **16–220 s — regime permanente.** Por mais de 3 min, nada muda de natureza: personagem imóvel no centro, “Nya” em órbita e travessia, círculo pulsante, fundo creme. A variação é só de densidade e posição das palavras (densa 100–116 s idêntica em gramática à de 0–16 s). É loop visual sustentado em estado puro — a repetição é o conteúdo.
4. **220–227,2 s — fade.** O quadro escurece gradualmente (222–226 s) até preto. Nem o fecho quebra o sistema: ele só apaga.

## Técnica/visual
- **Gancho 1–3 s (observado)**: personagem fofa de traço mínimo já em quadro, transformando-se até o ícone final aos 4 s. Gancho de reconhecimento/fofura, não de ação.
- **Sistema reproduzível**: emissor de uma única palavra (a sílaba cantada) com órbita/travessia, escala e rotação aleatórias controladas + círculo pulsante + figura central imóvel. Custo qualitativo: **baixíssimo** — tipografia animada simples, o sistema mais barato de todo o recorte; no motor, é um emissor de glifos parametrizado pela sílaba do refrão.
- **Tipografia integrada**: total — a letra é o cenário, o movimento e o assunto. A palavra não legenda a música: ela a encena.
- **Arco**: propositalmente nenhum. Nascimento do ícone → nascimento da palavra → regime → fade. A ausência de arco é a decisão estética (loop de Nico Nico, feito para repetir e para comentários rolando por cima).

## Leitura humanizada
Sensação: hipnose fofa — a mesma sílaba até virar paisagem. Momento memorável: aos 9–10 s, quando o primeiro “Nya” aparece e o espectador entende que é só isso, para sempre — e fica. O que a música ganha: um corpo tipográfico; a sílaba repetida vira enxame visível. Autoral/artesanal: traço de caderno, um fundo, uma palavra — economia extrema de doujin/era Nico Nico. Por que merece espaço entre 300: é o limite inferior de custo de um sistema visual musical completo e a prova de que tipografia generativa de uma palavra sustenta uma faixa inteira — referência direta para refrões de uma sílaba no MPB/funk.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M088](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M088-repeticao-com-variacao-minima.md). Style: [STYLE-M088](../../BIBLIOTECA-DE-ESTILOS/STYLE-M088-palavra-que-orbita.md). Técnica: [TECH-M088](../../BIBLIOTECA-DE-TECNICAS/TECH-M088-emissor-de-palavras-em-orbita.md). Ideia original derivada: visualizer vertical em que uma figura desenhada pelo motor fica imóvel no centro e a sílaba do refrão (ex.: o “ô” ou a palavra-gancho da faixa) é emitida em órbita ao redor dela, com círculo pulsante na grade de onsets e fade no fecho. Sem usar personagem, palavra ou voz da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral da fonte que oferece download, autoria/data declaradas nos metadados, inventário completo medido, contato 1 fps + 2 densas inspecionadas, cards e princípio produzidos. Limitações: sem escuta (muted) — a correspondência palavra×sílaba cantada é inferência do título/sistema visual, não escuta; licença não declarada — personagem/voz de terceiros, uso interno.
