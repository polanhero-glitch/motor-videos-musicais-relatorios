# M132 — OK Go, "This Too Shall Pass" (versão máquina de Rube Goldberg, 2010)

**Status: PARCIAL** (rebaixado na correção de fonte oficial de 2026-12-14; ver seção final) · Território A (videoclipes/performance/narrativa) · **Nível de análise: profundo** — justificativa: transição integrada à narrativa em estado puro — a máquina de causa-efeito é a montagem, com tipografia-objeto revelada pelo percurso; prioridade explícita do lote e sistema ausente no corpus. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: videoclipe de "This Too Shall Pass", OK Go (álbum *Of the Blue Colour of the Sky*, 2010), segunda versão oficial — máquina de Rube Goldberg em galpão de dois andares em Echo Park, Los Angeles — dirigido por Damian Kulash e James Frost com a Syyn Labs, segundo a descrição do upload e as fontes consultadas. James Frost também dirige M150 deste lote; os sistemas são opostos e isso ficou registrado.
- Fonte legítima pública sem login: o upload oficial do canal OK Go (`qybUFnY7Y8w`, 2010-03-02) recusou o download público com pedido de login/bot-check; nenhum cookie ou contorno foi usado. Cópia analisada do upload público de terceiro https://www.youtube.com/watch?v=-dJv7arn2lY — "OK Go - This Too Shall Pass - Rube Goldberg Machine version - Official", canal `MusickCenter`, publicado em 2011-02-08, descrição reproduzindo os créditos oficiais. Uploader distinto dos autores. Consulta e download em 2026-12-13/14. Status de acesso original registrado: **LOCAL_COMPLETO** da cópia de terceiro — classificação incorreta pelo protocolo, corrigida abaixo para fonte oficial **PARCIAL** e cópia de terceiro apenas como comparação auxiliar.
- Cópia analisada: 27.441.550 bytes, 854×480, 29,97 fps, 233,17 s (inventário: 233,10 s), codec h264, SHA-256 `205fdcd16f275b11a0d8b59716857d1b4abed9153c8669f74194c20611c1f59a`. A tentativa em 720p desse upload caiu com HTTP 403; a cópia é 480p.
- Licença: nenhuma licença livre declarada. Download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 80.628 visualizações no upload usado e 78.433.177 no upload oficial na consulta (números públicos dos uploads); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (233 thumbs) e densas a 2 fps de 60–75 s e 200–215 s, em `~/workspace/motor-validacao/etapa-4-lote9/evidencias/M132/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 6.986 frames decodificados, diff mediano 6,31, p90 16,78, máximo 94,45; 221 frames quase parados e 6.224 com diff > 2. Limiar de corte 27,56 → só 5 cortes candidatos (0,200; 185,385; 204,771; 207,941; 208,575 s), contra 186 grupos diff ≥ 10 e 56 grupos diff ≥ 18 — coerente com plano-sequência aparente e agitação interna contínua. Luma médio 97,9, saturação média 27,2%, RGB médio [100,5; 101,9; 91,5] — galpão neutro, cor vinda de objetos pontuais. Envelope: RMS mediano 0,1126, p95 0,1553, máximo 0,2002, silêncio 4,6%, 8 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–7 s** — membro da banda já coberto de tinta vermelha diante da câmera (estado final antecipado), grades e lixeiras ao fundo.
- **8–23 s** — disparo: carrinho vermelho, dominós e mecanismos de madeira em mesa/plataforma; câmera acompanha a energia.
- **24–47 s** — rampas e planos inclinados de madeira em escala crescente, membros em macacões esperando junto às estações (40–47 s).
- **48–73 s** — mesas de mecanismos, pneu descendo rampa (63–68 s) e revelação das letras infláveis rosa "OK" com tubos infláveis, membros sentados ao fundo (68–73 s, densa 60–75 s) — tipografia-objeto ocluída e revelada pelo percurso da câmera.
- **74–95 s** — câmera atravessa o galpão: mesa verde com carro em miniatura e montanhas de tecido (75–83 s), guitarra suspensa sobre copos d'água (84–91 s), membros em macacões azul/verde (92–95 s).
- **96–131 s** — membro de amarelo em sala doméstica encenada (96–119 s: papel de parede, cadeiras, guarda-chuvas coloridos) e mecanismos com bolas vermelhas (120–131 s); blocos mais escuros (luma 45,6–65,9).
- **132–167 s** — parede azul de mecanismos (132–143 s), cortina azul e globo metálico (144–155 s), TV ligada e globo azul rolando (156–167 s).
- **168–203 s** — retorno ao galpão amplo: membros em macacões, cones laranja, barris, carro de corrida branco (185–203 s); bloco 185–190 s com diff mediano 22,7, o maior da obra, e corte medido a 185,385 s.
- **204–227 s** — faixas suspensas com "GO" e o título da canção, balões amarelos (204–211 s, densa 200–215 s) e canhões de tinta colorida sobre a banda alinhada diante de parede branca (212–227 s). Cortes medidos a 204,771; 207,941; 208,575 s.
- **228–233,2 s** — preto com crédito de patrocínio ("State Farm") em texto pequeno.

Hipótese (não observação): que seja um único take sem cortes internos e que estações específicas toquem notas da faixa são descrições de terceiros; sem escuta e sem acesso à produção, afirma-se o plano-sequência aparente e a cadeia visível de disparos. Os 5 cortes candidatos podem ser viradas rápidas de câmera, não necessariamente cortes de montagem.

## Técnica/visual

Sistema: grafo físico de estações em que cada objeto dispara o próximo, câmera em percurso contínuo seguindo a energia, humanos em espera como escala e relógio, e tipografia como objeto do cenário (letras infláveis "OK", faixas do título) revelada por oclusão/percurso — não legenda sobreposta. O que ensina ao corpus: transição motivada por causa-efeito, distinta de coreografia-grupo (M111), metamorfose sem corte (M015/M025) e objeto gigante (M091); é o contraexemplo de preset de transição.

## Leitura humanizada

A graça não é a máquina ser complicada, é ela ser legível: dá para seguir a energia com o olho e torcer para o próximo disparo. A banda, de macacão, espera como quem sabe que vai se sujar — e a tinta do fim já estava no rosto do começo. Para o motor, é a lição de desenhar o grafo de disparos antes dos quadros: a palavra do refrão deve ser o objeto no fim da cadeia, não um texto colado por cima.

## Transferência (sem copiar)

- Estilo: [STYLE-M132-galpao-maquina-domestica.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M132-galpao-maquina-domestica.md)
- Técnica: [TECH-M132-causa-efeito-plano-sequencia.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M132-causa-efeito-plano-sequencia.md)
- Princípio: [PRINCIPIO-M132-transicao-e-a-maquina.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M132-transicao-e-a-maquina.md)

Aplicação original: cadeia de objetos do cotidiano disparando verso a verso, câmera virtual seguindo o objeto-energia, palavra do refrão como objeto físico revelado por oclusão. Não copiar a máquina, os macacões, as letras "OK", as faixas nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade de transição por causa-efeito e tipografia-objeto), não edit para postar nem produto final.

## Veredito

**PARCIAL** — obra integral apenas na cópia de terceiro (233,17 s), sistema visual distinto no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (upload de terceiro em 480p após bot-check no oficial, take único e sincronismo de terceiros, sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :232, porta 9132), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T02:48:11.764Z, fim 2026-12-14T02:53:45.938Z, duração 233.175 s, posição final 233.175 s, ended=True, 334 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 233.175 s, ended em 233.175 s. Capturas periódicas da tela em `evidencias/M132/capturas-passagem-integral-M132.jpg`; log completo em `log-reproducao-integral-M132.json` e player em `player-passagem-integral-M132.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.


## Correção de fonte oficial (2026-12-14)

Correção executada conforme `CORRECAO-MUSE-M132-FONTE-OFICIAL-ANTES-LOTE-10.md`, preservando a trilha acima. Registro completo em `CORRECAO-FONTE-OFICIAL-M132.md` e log em `log-stream-oficial-M132.json`.

- ID oficial conferido: `qybUFnY7Y8w` (o citado na análise; a variante `qybUFnY7Yw8` da instrução não é o ID do upload). URL: https://www.youtube.com/watch?v=qybUFnY7Y8w — título apresentado pelo player oficial: "OK Go - This Too Shall Pass - Rube Goldberg Machine - Official Video", canal OK Go, duração apresentada 234 s (3:54).
- Tentativas de transmissão oficial em 2026-12-14, Chrome/Xvfb com perfil novo, sem login, sem cookies, sem download e sem contornar restrição, áudio muted (nenhuma escuta alegada): (1) player incorporado oficial, velocidade normal, erro HTML5 código 5 aos 47,5 s; (2) página oficial de exibição, reproduziu o início e exibiu "Something went wrong. Refresh or try again later." por volta dos 50 s; (3) player incorporado com qualidade baixa solicitada, mesmo erro código 5 aos 47,5 s; (4) player incorporado com recarregamento no ponto do erro, avançou até 59,95 s e repetiu o erro código 5 três vezes no mesmo ponto. Nenhuma tentativa alcançou o fim; não houve passagem integral da fonte oficial nesta VM.
- Classificação corrigida: fonte oficial **PARCIAL** (acessível e reproduzível só até cerca de 60 s neste ambiente); não é `STREAM_COMPLETO` e não é `NAO_ACESSIVEL`, pois título, canal, duração e o trecho inicial foram efetivamente apresentados e reproduzidos. A cópia de terceiro (upload `MusickCenter`, 854×480, SHA-256 acima) permanece apenas como comparação auxiliar, com inventário e passagem integral próprios já registrados; nenhum hash ou medida dela foi transferido para a fonte oficial.
- Inventário visual e folhas densas da fonte oficial: não produzidos, porque a transmissão não permitiu inventário local nem reprodução completa; não se alega decodificação integral de frames da fonte oficial. Capturas distribuídas das tentativas foram geradas localmente (`capturas-stream-oficial-M132.jpg`, SHA-256 `9ce9c1a44ff7e11af5482a46a9ac18f87abc9cd745285c846e09570881fae9f7`, mantida no workspace por ser binário; log textual publicado ao lado desta análise).
- Consequência: **M132 não mantém ANALISADA_COMPLETA** sustentada apenas pelo upload de terceiro. Status final desta correção: **PARCIAL**. Substituição legítima da referência só será proposta após autorização do revisor, conforme a instrução; nenhuma substituição foi feita e nenhuma outra referência foi alterada.
