# M067 — Norman McLaren, *Synchromy* (1971) — barras que são notas

**Status: ANALISADA_COMPLETA**. Território do Lote 5, bloco D (motion/visualizers): visualizer puro — imagem e som nascidos do mesmo sistema gráfico.

## Identificação e acesso
- Obra: filme de Norman McLaren para o National Film Board of Canada (1971). O NFB descreve o experimento: McLaren fotografou cartões com linhas, organizou as formas na área da trilha óptica do filme e gerou notas e acordes; as mesmas formas, coloridas, viram a imagem — sincronização exata entre som e imagem por construção. Os créditos em tela da cópia confirmam NFB, título bilíngue "Synchromy/Synchronie" e o nome do autor. Autoria sustentável por fonte institucional e créditos da cópia.
- Fonte direta: https://archive.org/details/1971synchromynormanmclaren — arquivo `1971_Synchromy_Norman McLaren.mp4` baixado do download oferecido em 2026-12-13 (216.790.895 bytes, confere com os metadados; criador "Norman McLaren", data "1971").
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 459,21 s, incluindo créditos iniciais ~0–30 s e finais ~450–459 s; o corpo visual vai de ~31 a ~449 s).
- Licença/origem: metadados sem licença declarada; download oferecido não é licença de reutilização. Análise interna apenas, obra não redistribuída, evidências só contato sheets reduzidas.
- Arquivo: 1440×1080 (4:3), 23,976 fps, H.264+AAC, 11.010 frames decodificados, SHA-256 `b340d88b9ef84e966dbb149715832d48386f203d01bd9496f3fa4f9715f4d6e3`.

## Método
Pipeline dos lotes anteriores: todos os **11.010 frames** decodificados e medidos (decode integral reduzido a 160 px de largura), contato 1 fps + 2 densas (30–46 s, nascimento do campo azul; 224–240 s, capítulo amarelo→verde-azulado), envelope/onsets medidos sem escuta, passagem integral no Chrome/Xvfb com áudio `muted` e log, segunda passagem pausada sobre as folhas. **Sem escuta e sem alegação de sincronismo fino**: a correspondência som-imagem é descrita como princípio de construção documentado pelo NFB, não como percepção auditiva minha. Inventário computacional ≠ inspeção humana de todos os frames.

## Inventário temporal (observado/medido)
- Diff mediano 2,14/255, p90 16,44, com 4.043 frames quase parados: longos campos de cor estáveis pontuados por mudanças de padrão. São **110 transições fortes agrupadas** (diff ≥ 25) e 31 picos pelo limiar do pipeline (41,48), concentrados nas trocas de capítulo de cor.
- Luma médio 73,2, saturação média 66,3%: cor saturada como matéria principal, com capítulos cromáticos nítidos na folha de contato.
- Áudio medido: RMS mediano 0,040, p95 0,169, máximo 0,271, silêncio 22,0%, 216 onsets — compatível com notas/acordes espaçados sobre silêncio (medição, sem escuta).
- Intensidade visual por bloco cresce ao longo da obra: diff mediano ~0,25 nos capítulos iniciais (30–90 s), 6–7 nos capítulos vermelho/roxo (150–210 s), 10,23 em 300–330 s e 21,26 em 420–450 s — o sistema acelera e adensa até o fecho (medição).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–30 s — créditos.** Logotipo NFB, cartelas bilíngues "The National Film Board of Canada presents / Synchromy / Synchronie" e créditos de som óptico e realização em texto pequeno sobre preto.
2. **~31–132 s — capítulo azul.** Campo azul profundo nasce do preto (30–32 s, densa), uma barra vertical clara se instala (32–46 s) e o padrão evolui: barras pontilhadas brancas aparecem e somem (33, 38, 60, 66, 70–80 s), barras ciano se multiplicam (90–129 s) até o adensamento final do capítulo (130–132 s).
3. **~133–223 s — vermelho, roxo, magenta.** Preto de transição (133–142 s), barras vermelho/roxo emolduradas por preto (143–189 s) ganhando pontilhados e grades (165–199 s), capítulo magenta com grades de pontos claros (190–223 s).
4. **~224–259 s — amarelo e verde-azulado.** Campo amarelo com grade de pontos e barra magenta central (224–229 s, densa), troca brusca para barras verde-azuladas e roxas (230–249 s), adensamento multicolorido breve (250 s) e preto (251–259 s).
5. **~260–343 s — arco-íris de barras.** Vermelho/rosa em barras finas (260–288 s), verde (289–299 s), azul com pontilhados (300–329 s), vermelho/preto em grades (330–343 s) — o padrão de barras vira textura quase contínua.
6. **~344–449 s — dissolução e fecho.** Barras em tons terrosos e cinzas (344–419 s) com irrupções de cor plena (368–379 s), retorno ao azul/magenta (420–443 s) e redução final a grades de pontos que encolhem até uma única barra azul sobre preto (444–449 s).
7. **~450–459 s — créditos finais** em texto pequeno sobre preto.

## Técnica/visual
- **Som gráfico (graphical sound)**: o princípio documentado é que as formas que geram o som na trilha óptica são as mesmas que, coloridas, compõem a imagem. O observável na cópia: barras verticais, pontilhados e grades cuja largura, posição e repetição mudam em capítulos — uma partitura que se vê. Não afirmo mapeamento nota-a-nota sem escuta; afirmo o sistema e sua evolução visual medida.
- **Visualizer puro**: não há personagem, letra nem narrativa; a estrutura é a da música gerada — capítulos de cor como movimentos, densidade de padrão como intensidade (diff mediano crescente por bloco).
- **Gancho 1–3 s**: créditos sobre preto — gancho nulo em feed. O gancho real é aos ~31 s, quando o azul nasce do preto. Lição: visualizer precisa entrar já no sistema, sem moldura institucional.
- **Arco**: um instrumento só, do esparso ao denso, com capítulos de cor e redução final a uma barra — arco de intensidade, não de história.
- **Imagem × som**: por construção documentada, identidade total; na análise, relação declarada como princípio, não percebida (muted). Para o motor, é o limite teórico do visualizer: gerar imagem e som da mesma estrutura de dados.
- **Densidade/respiro**: respiro é campo de cor estável e preto entre capítulos; densidade é grade fina e troca rápida de padrão no terço final.
- **Tipografia integrada**: só créditos bilíngues; a "escrita" da obra são as barras — tipografia abstrata, partitura sem letras.
- **Transições motivadas**: troca de capítulo de cor e de gramática de padrão (barra→pontilhado→grade), sem dissoluções decorativas observáveis nas folhas.
- **Vertical/celular**: barras verticais são nativamente verticais — o sistema inteiro sobrevive e até ganha em 9:16; cor saturada em tela pequena mantém legibilidade total. É o visualizer mais "mobile" do lote, apesar de 1971.
- **Interpretação**: ver o que se ouve, literalmente. A obra prova que um sistema generativo mínimo (forma repetida com regras) sustenta 7 minutos sem nenhum asset externo.

## Leitura humanizada
Sensação: olhar para dentro de um instrumento — um órgão de luz tocando a si mesmo. Gancho: o azul nascendo do preto (31 s). Momento memorável: o capítulo amarelo com grade de pontos (224–229 s) trocando de uma vez para o verde-azulado — a cor como acorde. O que a música ganha: um corpo visível; mesmo sem ouvir, a folha de contato mostra a forma da peça. Espontâneo/artesanal/autoral: autoral de sistema, artesanal na origem (cartões fotografados) e generativo no resultado. Por que merece espaço entre 300: é a referência-limite do visualizer reproduzível de baixo custo — uma regra, nenhuma biblioteca de assets, estrutura completa.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M067](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M067-ver-o-que-se-ouve.md). Style: [STYLE-M067](../../BIBLIOTECA-DE-ESTILOS/STYLE-M067-barras-que-sao-notas.md). Técnica: [TECH-M067](../../BIBLIOTECA-DE-TECNICAS/TECH-M067-som-grafico-por-colunas.md). Ideia original derivada: visualizer vertical para MPB em que cada nota/voz da canção vira uma coluna de cor com altura e pontilhado próprios, capítulos de cor por seção da música (verso, refrão, ponte) e redução final a uma coluna só — sistema gerado da análise da faixa, sem formas, cores nem estrutura literal da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, autoria sustentada por fonte institucional e créditos, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted) — sincronismo som-imagem descrito como princípio documentado, não percebido; sem licença declarada — uso interno.

## Registro da passagem integral
- Chrome for Testing/Xvfb, player local `player-passagem-integral-M067.html`, vídeo `muted`, `playbackRate=1.0`, sem seek: eventos registrados [('play', 0), ('playing', 0), ('pause', 459.2), ('ended', 459.2)] — nenhum `seeking`/`seeked`/`waiting`/`stalled`.
- Início 2026-12-13T19:11:38.865Z, fim 2026-12-13T19:22:02.927Z (parede: 624 s para 459.2 s de obra — reproduções em paralelo na mesma VM avançaram abaixo do tempo real estrito, limitação declarada como nos lotes anteriores; `playbackRate` permaneceu 1.0 e a posição avançou monotonicamente).
- 624 amostras de posição (1 por segundo de parede), salto mediano 0.684 s, salto máximo 1.004 s, nenhuma amostra pausada antes do fim, posição final 459.21 s, `ended=true`.
- Capturas da janela em `evidencias/M067/capturas-passagem-integral-M067.jpg` (workspace de validação). Áudio muted: sem escuta, sem alegação de sincronismo fino.
