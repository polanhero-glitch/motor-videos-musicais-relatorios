# M087 — Larry Cuba, “Calculated Movements” (1985) — enxame de segmentos

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: filme de animação computacional de Larry Cuba, 1985 (criador e data declarados nos metadados; créditos no quadro confirmam “Copyright 1985 Solid State Animation” e “Larry Cuba” no fecho, 377–380 s). Segmentos brancos sobre fundo escuro se multiplicam, alinham, enxameiam e dispersam em movimentos calculados — visualizer generativo antes do termo existir.
- Fonte direta: https://archive.org/details/1985LarryCubaCalculatedMovements — derivada Ogg Video oferecida pelo archive.org (“1985, Larry Cuba Calculated Movements.ogv”, 28.867.712 bytes, confere com os metadados) baixada em 2026-12-13. O MP4 original do item tem 230.298.030 bytes; conclusões valem para a cópia analisada (400×300).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 389,0 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada — análise interna apenas, não redistribuída; evidências só folhas reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 400×300, 24 fps, Theora, 9.336 frames, SHA-256 `da180589f1a17dd8419af54cdf337b233b7c806f081951485cbf0c067ef16a0f`.

## Método
Mesmo pipeline dos Lotes 1–5 (adaptação do piloto M001): todos os **9.336 frames** decodificados e medidos (decode integral em escala reduzida, aspecto preservado), contato 1 fps + 2 densas inspecionadas visualmente com timestamps, envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log. Observação separada de medição e de hipótese; sincronismo fino corte×batida não é alegado (sem escuta) — apenas co-ocorrência medida entre onsets e grupos de mudança. Inventário integral no workspace de validação; aqui vão CSV resumido, métricas, envelope e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Registro da passagem integral
Passagem integral muted no Chrome sobre Xvfb (display virtual, sem escuta): início 2026-12-13T20:31:41.949Z, fim 2026-12-13T20:38:11.857Z, duração 389.04 s, posição final 389.04 s, `ended`=true, 389 amostras a ~1/s com rate 1,0, eventos: play@0.0s, playing@0.0s, pause@389.0s, ended@389.0s. Sem seek, sem pausa intermediária. Capturas da janela em `evidencias/M087/capturas-passagem-integral-M087.jpg`; log completo em `log-reproducao-integral-M087.json`.

## Inventário temporal (observado/medido)
- Diff mediano 2,57/255, p90 6,91, máximo 208,14 (o leader); só 15 cortes candidatos e 74 grupos a diff ≥ 10 em 389 s — movimento contínuo, quase nenhum corte: o sistema se transforma sem editar. Saturação média 0,2% (preto e branco puro), luma médio 57,2. Blocos mais agitados: 300–315 s (diff mediano 7,0–9,2) e 240–245 s (6,8); créditos iniciais 10–40 s quase parados (0,3–0,7).
- Áudio medido: RMS mediano 0,0124, p95 0,0409, máximo 0,0756, silêncio 35,9%, 0 onsets pelo critério de salto — trilha muito baixa/esparsa nesta cópia; nenhuma afirmação de sincronismo é feita.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–44 s — leader e créditos que se montam.** Contagem regressiva de leader de filme (8→3, 0–6 s), preto, e os créditos surgem como partículas que se juntam em texto (“Calculated Movements”, 18–21 s; apoios e som, 24–44 s). Anti-gancho de cinema: a obra começa como projeção, não como feed — registrar sem romantizar.
2. **44–97 s — primeiros segmentos.** Traços e ângulos brancos soltos nascem poucos (44–50 s, densa 40–56 s) e se multiplicam até dezenas derivando pelo quadro (60–80 s), depois rareiam até quase sumir (88–97 s). Primeira respiração do sistema: nasce, enxameia, dispersa.
3. **98–202 s — a grade entra.** Fundo ganha linhas horizontais finas (como pauta) e os segmentos viram blocos com sombra, formando setas, tramas, colunas e grades (98–140 s), ondas de blocos (140–175 s) e formações simétricas (175–202 s). O vocabulário cresce sem trocar de elemento: é sempre o mesmo segmento, em outra regra de vizinhança.
4. **203–239 s — enxame diagonal.** As formações viram uma nuvem alongada que gira e se dobra sobre si (203–239 s), o momento mais “orgânico” — parece fumaça feita de réguas.
5. **240–344 s — densidade máxima e frases curtas.** Blocos grandes, letras ilegíveis de segmentos (300–308 s, densa 300–316 s), esvaziamentos súbitos (308–309 s: quadro quase vazio) e novas frases (312–344 s). O sistema aprende a pontuar: enche, esvazia, recomeça.
6. **345–389 s — dispersão e créditos.** Os segmentos voltam a ser traços soltos derivando (345–371 s), o título se remonta (372–376 s), “Larry Cuba” (377–380 s) e créditos de produção/arquivo (382–388 s). Fecha como abriu: texto feito de partículas.

## Técnica/visual
- **Gancho 1–3 s (observado)**: contagem de leader — nenhum gancho de feed; o interesse nasce aos 44 s com os primeiros segmentos. Valor aqui é de sistema, não de abertura.
- **Sistema reproduzível**: um único elemento (segmento/bloco) + regras de agente (nascer, derivar, alinhar em grade, enxamear, dispersar) + fundo-pauta opcional. Custo qualitativo: **baixo** para o motor — é simulação 2D simples em CPU, parametrizável por seção da música (densidade, alinhamento, velocidade). É o visualizer generativo mais barato deste recorte.
- **Tipografia integrada**: créditos montados pelas próprias partículas — texto como estado temporário do enxame.
- **Arco**: partículas → texto → traços → grade → enxame → frases densas → dispersão → texto. Seis minutos e meio sustentados por uma regra.

## Leitura humanizada
Sensação: ver uma revoada de pássaros feita de réguas — ordem e deriva ao mesmo tempo. Momento memorável: o esvaziamento súbito aos 308 s, quando o quadro quase limpa e o sistema respira antes da frase seguinte. O que a música ganha (hipótese, sem escuta): uma partitura visível — a grade de fundo literalmente parece pauta. Autoral: pioneirismo de computação gráfica dos anos 1980, com assinatura nos créditos de partículas. Por que merece espaço entre 300: é a prova de que um elemento e poucas regras sustentam uma obra longa inteira — o modelo de custo mínimo para visualizer do motor, sem preset de efeito.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M087](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M087-uma-regra-muitos-movimentos.md). Style: [STYLE-M087](../../BIBLIOTECA-DE-ESTILOS/STYLE-M087-enxame-de-segmentos.md). Técnica: [TECH-M087](../../BIBLIOTECA-DE-TECNICAS/TECH-M087-campo-de-agentes-com-regras.md). Ideia original derivada: visualizer de MPB em que segmentos/letras da própria tipografia do motor nascem, alinham em grade no refrão, enxameiam na ponte e dispersam no fecho, montando o título da música como estado final do enxame. Sem copiar formações, créditos ou trilha da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral da fonte que oferece download, autoria/data declaradas e confirmadas nos créditos do quadro, inventário completo medido, contato 1 fps + 2 densas inspecionadas, cards e princípio produzidos. Limitações: cópia é a derivada oferecida (400×300) e inclui leader de projeção; áudio muito baixo nesta cópia e sem escuta (muted) — nenhuma relação música×movimento é alegada; licença não declarada, uso interno.
