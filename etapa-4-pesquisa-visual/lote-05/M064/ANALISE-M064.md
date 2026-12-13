# M064 — Bruce Conner, *Cosmic Ray* (1961/1962) — colagem de arquivo como percussão

**Status: ANALISADA_COMPLETA**. Território do Lote 5, bloco C (edits autorais): colagem de arquivo/fotografia, edit cinematográfico musical anterior ao videoclipe industrial.

## Identificação e acesso
- Obra: curta experimental de Bruce Conner, montagem rápida de material encontrado (found footage) sobre música de Ray Charles — a autoria é sustentável por fontes institucionais: Harvard Film Archive lista "Cosmic Ray, directed by Bruce Conner, US, 1961, 16mm, black & white, 4 min" e descreve o uso da música de Ray Charles; a National Film Preservation Foundation registra o filme como "fast-paced found footage film cut to a Ray Charles soundtrack", preservado pela Anthology Film Archives. Não é fan edit: é obra autoral de colagem, com o material alheio assumido como matéria.
- Fonte direta: https://archive.org/details/cosmic_ray — arquivo `508.mp4` baixado do download oferecido em 2026-12-13 (54.211.236 bytes, confere com os metadados do item; criador declarado "Bruce Conner", data "1962", coleção `opensource_movies`).
- **Status de acesso: LOCAL_COMPLETO** (cópia integral do item, 253,22 s). Atenção: a cópia inclui líder de contagem regressiva e marcas de laboratório no início (~0–31 s, números 10/7/4/3 e "START" invertido aos ~31 s) e cauda preta no fim (~230–253 s); a obra propriamente dita ocupa aproximadamente 31–230 s. A análise distingue cópia e obra.
- Licença/origem: metadados sem licença declarada. Download oferecido não é licença de reutilização; análise interna apenas, obra não redistribuída, evidências só contato sheets reduzidas. A cópia contém nudez de arquivo (corpos de strip-tease, motivo recorrente) — registrado como conteúdo da obra, sem destaque gráfico nas evidências além das folhas reduzidas do protocolo.
- Arquivo: 652×444, 25 fps, H.264+AAC, 6.331 frames decodificados, SHA-256 `ae673e91c75d5d04f04dc430d42db5b6909e9b0a4e59c465c8ff645967e3dec4`.

## Método
Pipeline dos lotes anteriores: todos os **6.331 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado), contato 1 fps + 2 densas (31–47 s, entrada da obra após o líder; 180–196 s, dentes/fogos/mira/guerra), envelope/onsets medidos sem escuta, passagem integral em velocidade normal no Chrome for Testing/Xvfb com áudio `muted` e log, segunda passagem de inspeção pausada sobre as folhas. Observação separada de hipótese; sincronismo fino com a faixa não é alegado (sem escuta). Inventário computacional ≠ inspeção humana de todos os frames.

## Inventário temporal (observado/medido)
- Diff mediano 8,73/255, p90 48,57 — o p90 é extremo: quase metade dos segundos contém trocas quase totais de imagem. São **290 transições fortes agrupadas** (diff ≥ 25) em ~200 s de obra; o limiar de corte do pipeline (max(18, p99,5) = 135,19) só captura 23 picos, porque aqui "corte" é a norma, não o evento. Frames quase parados: 702, concentrados no líder e na cauda preta.
- Luma médio 80,1, saturação 0,0%: preto e branco integral, com brancos estourados (círculo luminoso recorrente, explosões, flashes) como acento rítmico visual.
- Áudio medido: RMS mediano 0,171, p95 0,265, máximo 0,326, silêncio 4,8%, 246 onsets pelo critério de salto. O diff mediano por bloco sobe de 6,13 (0–60 s, inclui líder) para 10,52 (60–120 s), 12,01 (120–180 s) e 14,06 (180–240 s) — intensificação visual mensurável sem escuta; correspondência com a dinâmica da faixa é hipótese declarada.

### Blocos (observado nas folhas 1 fps e densas, com timestamps da cópia)
1. **0–31 s — líder.** Preto, contagem regressiva com mira circular (10 aos 8 s, 7 aos 10 s, 4 aos 12 s, 3 aos 14 s), marcas manuscritas e "START" invertido (~31 s). Não é a obra; é a cópia se apresentando como película.
2. **~31–67 s — ignição.** Mar, olho/símbolo, luzes noturnas riscando (36–38 s, densa), estrela e losango luminosos (39–41 s), espiral (43 s), corpo com colares sob luzes (44–47 s), cidade de luzes verticais (50–62 s) e o círculo branco cheio (63 e 66 s) como batida visual.
3. **~68–129 s — o corpo-motivo.** Dançarina de strip-tease em fundo preto retorna em variações (68–72, 77–78, 81–82, 92–93 s), intercalada com círculo branco (83 s), figura masculina ao ar livre (89–90 s), pernas e gestos (95–97 s), rostos e torsos em close estourado (102–116 s), anéis concêntricos (117, 125 s) e explosão/palmeira de fogo (120 s).
4. **~130–179 s — máquina e carne.** Pirâmide (132 s), corpos de costas e de quatro (134–135 s), meia-esfera/cúpula com corpo (138–139 s), texto parcial de arquivo (141 s), cabelos em explosão de luz (145–147 s), torsos (148–149, 155–156 s), grade de luzes (161 s), corpos reclinados em sequência (165–179 s) e um desenho animado de rato aos 179 s.
5. **~180–230 s — guerra, dentes, mira.** Fogos sobre corpo (180–186 s, densa), fileira de dentes com texto invertido "No Brushing" (182–183 s), mira circular repetida como refrão gráfico (186–194 s), soldado e bandeira (190, 194 s), multidão e desfile (198, 204 s), rato de desenho de novo (201 s), navio e explosões (203–207 s), corpos e fogo (210–218 s), mulheres de época (220–225 s), círculo branco final (224 s) e mira fechando (228–229 s).
6. **~230–253 s — cauda preta da cópia**, sem imagem.

## Técnica/visual
- **Colagem por corte seco em alta frequência**: a operação observável é justapor fragmentos de arquivo muito heterogêneos (strip-tease, guerra, desenho animado, publicidade de pasta de dentes, miras de laboratório) sem transição suave; o sentido nasce da colisão e da repetição de motivos (círculo branco, mira, corpo dançando, explosão). Não afirmo software nem processo de bancada além do observável: corte, repetição e retorno de motivo.
- **Gancho 1–3 s**: na cópia, é líder preto — gancho nulo em feed. Na obra (~31 s em diante), o gancho é a estranheza imediata: mar, olho, luzes riscando. Lição: o arquivo precisa entrar já colidindo; moldura de película só funciona para quem já conhece o cânone.
- **Arco**: ignição luminosa → corpo-motivo → máquina/carne → guerra e mira. Não há narrativa; há escalada de densidade (diff mediano crescente por bloco) e retorno de motivos como refrão.
- **Imagem × letra**: sem texto de letra em tela; os únicos textos são de arquivo (dentes, miras, "START"). A relação com a canção é rítmica e de textura — hipótese sustentada pela curva de diff e pelos 246 onsets medidos, sem escuta.
- **Densidade/respiro**: densidade máxima quase sem respiro; o respiro é o preto entre flashes e o círculo branco cheio, que funciona como pausa luminosa. É o polo oposto do plano longo (M003/M029) e mais extremo que o espelho contínuo de M043: aqui tudo corta.
- **Tipografia integrada**: nenhuma autoral; a tipografia é found footage (publicidade, líder), tratada como imagem, inclusive invertida — ilegibilidade como textura.
- **Transições motivadas**: corte por colisão de motivo (círculo→círculo, corpo→explosão, mira→olho); a motivação é formal, não narrativa.
- **Vertical/celular**: motivos centrais e alto contraste sobrevivem a crop 9:16, mas a frequência de troca (290 transições fortes) em tela pequena vira ruído; o círculo branco e a mira, porém, são ícones verticais perfeitos.
- **Interpretação**: desejo, guerra e consumo como o mesmo fluxo de imagens da América do pós-guerra; a crítica está na montagem, não em nenhum plano isolado. É o edit autoral como percussão: o arquivo é o instrumento.

## Leitura humanizada
Sensação: uma televisão antiga zapeando sozinha em velocidade impossível, com o corpo dançando voltando como refrão. Gancho: as luzes riscando no preto logo após o líder (36–38 s). Momento memorável: os dentes gigantes com "No Brushing" invertido no meio dos fogos (182–183 s) — o absurdo publicitário dentro da guerra. O que a música ganha: um corpo visual de flashes; a faixa vira trilha de um sonho febril americano. Espontâneo/artesanal/autoral: autoral de montagem; o material é alheio e assumido, a autoria está no corte e no retorno do motivo. Por que merece espaço entre 300: é um dos marcos fundadores do edit musical autoral com arquivo — prova de que colisão e repetição, sem nenhum plano "bonito" isolado, sustentam uma obra inteira.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M064](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M064-arquivo-como-percussao.md). Style: [STYLE-M064](../../BIBLIOTECA-DE-ESTILOS/STYLE-M064-colagem-estroboscopica-de-arquivo.md). Técnica: [TECH-M064](../../BIBLIOTECA-DE-TECNICAS/TECH-M064-corte-por-motivo-que-retorna.md). Ideia original derivada: edit de MPB feito só de arquivo brasileiro heterogêneo (comercial antigo, cinejornal, desenho, foto de família) cortado em alta frequência sobre um samba, com um motivo-âncora retornando como refrão visual (um círculo de luz, uma roda, um rosto) e respiro de tela cheia branca/preta nos acentos — sem imagens, canção nem motivos da obra analisada, e com densidade calibrada para celular.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, autoria sustentada por fontes institucionais, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted), correspondência rítmica imagem-música é hipótese a partir das curvas medidas; cópia com líder e cauda preta (obra ≈31–230 s dentro de 253,22 s); sem licença declarada — uso interno; contém nudez de arquivo.

## Registro da passagem integral
- Chrome for Testing/Xvfb, player local `player-passagem-integral-M064.html`, vídeo `muted`, `playbackRate=1.0`, sem seek: eventos registrados [('play', 0.1), ('playing', 0.1), ('pause', 253.2), ('ended', 253.2)] — nenhum `seeking`/`seeked`/`waiting`/`stalled`.
- Início 2026-12-13T19:02:04.857Z, fim 2026-12-13T19:10:29.962Z (parede: 505 s para 253.2 s de obra — reproduções em paralelo na mesma VM avançaram abaixo do tempo real estrito, limitação declarada como nos lotes anteriores; `playbackRate` permaneceu 1.0 e a posição avançou monotonicamente).
- 505 amostras de posição (1 por segundo de parede), salto mediano 0.502 s, salto máximo 0.722 s, nenhuma amostra pausada antes do fim, posição final 253.24 s, `ended=true`.
- Capturas da janela em `evidencias/M064/capturas-passagem-integral-M064.jpg` (workspace de validação). Áudio muted: sem escuta, sem alegação de sincronismo fino.
