# M090 — Mary Ellen Bute, “Tarantella” (1940) — capítulos de cor e linha

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: filme abstrato musical de Mary Ellen Bute, 1940 — formas, discos, linhas e letras dançam em capítulos de cor sobre a música de Edwin Gerschefski (créditos no quadro: “TED NEMETH STUDIOS Presents”, título “TARANTELLA”, “a swift moving dance”, “MARY E. BUTE”, “EDWIN GERSCHEFSKI”, 27–71 s). O título do item grafa “BUTE” corretamente nos metadados atuais; o identificador do item traz “BUTTE” — registra-se a grafia do identificador sem reproduzi-la como nome da artista.
- Fonte direta: https://archive.org/details/1940MARYELLENBUTTETarantella — derivada Ogg Video oferecida pelo archive.org (“1940_MARY ELLEN BUTTE tarantella.ogv”, 21.297.324 bytes, confere com os metadados) baixada em 2026-12-13. O MP4 original do item tem 168.295.924 bytes; conclusões valem para a cópia analisada (532×300, com pillarbox).
- **Camadas da cópia**: esta cópia traz cartões explicativos modernos sobrepostos no início (texto sobre as abstrações de Bute, 0–22 s) e uma página de dicionário inserida (76–93 s) que não são de 1940 — são moldura de arquivo/divulgação. A análise separa essa moldura da obra.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 288,39 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada — análise interna apenas, não redistribuída; evidências só folhas reduzidas. Download oferecido não é licença de reutilização. (Idade da obra não é tratada aqui como licença.)
- Arquivo: 532×300, 29,97 fps, Theora, 8.643 frames, SHA-256 `ffcffe9275345a5373219a6f6f754b912b02b1f74b625c227818f176edef1007`.

## Método
Mesmo pipeline dos Lotes 1–5 (adaptação do piloto M001): todos os **8.643 frames** decodificados e medidos (decode integral em escala reduzida, aspecto preservado), contato 1 fps + 2 densas inspecionadas visualmente com timestamps, envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log. Observação separada de medição e de hipótese; sincronismo fino corte×batida não é alegado (sem escuta) — apenas co-ocorrência medida entre onsets e grupos de mudança. Inventário integral no workspace de validação; aqui vão CSV resumido, métricas, envelope e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Registro da passagem integral
Passagem integral muted no Chrome sobre Xvfb (display virtual, sem escuta): início 2026-12-13T20:26:49.126Z, fim 2026-12-13T20:31:37.892Z, duração 288.15 s, posição final 288.15 s, `ended`=true, 288 amostras a ~1/s com rate 1,0, eventos: play@0.0s, playing@0.0s, pause@288.2s, ended@288.2s. Sem seek, sem pausa intermediária. Capturas da janela em `evidencias/M090/capturas-passagem-integral-M090.jpg`; log completo em `log-reproducao-integral-M090.json`.

## Inventário temporal (observado/medido)
- Diff mediano 0,38/255 — o mais baixo do recorte — p90 4,21, máximo 149,07; 5.052 de 8.643 frames quase parados (cartões de texto da cópia + formas lentas) e 94 grupos a diff ≥ 10. Luma médio 69,4, saturação média 37,9%. Blocos mais agitados: 130–135 s (diff mediano 5,8) e 120–125 s (3,9), no capítulo azul; os capítulos rosa/magenta finais são calmos por frame (0,2–0,6) mas trocam de mundo por corte de cor.
- Áudio medido: RMS mediano 0,0583, p95 0,092, silêncio 9,8%, só 8 onsets pelo critério de salto — trilha orquestral contínua nesta cópia; nenhuma sincronização fina é alegada.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–27 s — moldura moderna (não é a obra).** Cartões de texto explicativos sobre preto e o logotipo azul do estúdio surgindo (23–28 s). Registrar como camada da cópia; o gancho de 1940 só começa depois.
2. **27–71 s — créditos que dançam.** Disco preto sobre vermelho cresce (28,5–29,5 s) e as letras de “TARANTELLA” entram uma a uma como formas azuis que se dobram até virar letra (30–36,5 s, densa 28–44 s); a palavra se dissolve numa onda azul e numa boca vermelha (37–40 s); discos azul/vermelho/branco pulsam (40–52 s); “dance”, créditos de Bute e Gerschefski em letras que se montam (45–71 s). Tipografia como coreografia, em 1940.
3. **71–101 s — dicionário e primeira geometria.** Página de dicionário com aranha (76–93 s, camada da cópia), depois faixas diagonais vermelhas/brancas com fragmentos (94–99 s) e disco azul dentro de anel preto sobre vermelho (100 s).
4. **101–139 s — capítulo azul.** Pontos e linhas finas sobre preto/azul profundo, esfera azul, nebulosa azul que ocupa o quadro (118–138 s) com pontos vermelhos/azuis derivando. O capítulo mais “cósmico” e o de maior diff mediano.
5. **139–167 s — capítulo vermelho.** Oval vermelho com zigzags pretos que redesenham a cada instante (139–160 s), depois alvo concêntrico vermelho/azul que cresce sobre azul (163–167 s, densa 164–180 s).
6. **167–194 s — capítulo rosa da linha.** Fundo rosa claro e linhas magenta/brancas que se desenham, dobram e somem como fitas (167–193 s) — o gesto mais livre da obra, quase caligrafia.
7. **194–252 s — capítulo magenta geométrico.** Fundo magenta com fragmentos, diagonais, grades de losangos (220–224 s) e retorno ao rosa claro com anéis e zigzags (225–251 s).
8. **252–288,4 s — fecho.** Magenta com ponto branco derivando, disco branco que cresce (274–276 s), rosa claro e “END” desenhado (282 s), preto final.

## Técnica/visual
- **Gancho 1–3 s (observado)**: nesta cópia, cartão de texto moderno — anti-gancho de arquivo. O gancho da obra é aos 30–36 s: letras que dançam até formar o título. Registrar as duas coisas separadas.
- **Sistema reproduzível**: capítulos de cor, cada um com um vocabulário de forma (disco, linha, zigzag, fragmento) e uma paleta fechada, trocando de mundo por corte. Custo qualitativo: **baixo** para o motor — formas 2D simples por capítulo, partitura de cores por seção da música; é o modelo “um mundo por frase” em estado puro.
- **Tipografia integrada**: letras como formas dançantes que se montam e dissolvem — anterior ao motion design comercial por décadas.
- **Arco**: créditos dançantes → azul cósmico → vermelho rítmico → rosa caligráfico → magenta geométrico → END desenhado. A cor é a estrutura.

## Leitura humanizada
Sensação: uma dança que trocou o corpo por cor — cada capítulo é um passo com outra roupa. Momento memorável: as letras azuis se dobrando até virar “TARANTELLA” (30–36 s) e a linha magenta desenhando no rosa (170–180 s). O que a música ganha: corpo visível frase a frase; a tarantela, dança rápida, ganha capítulos que giram como a dança pede. Autoral: pioneira da animação abstrata musical, com créditos como parte da coreografia. Por que merece espaço entre 300: prova de 1940 de que capítulo de cor + forma simples sustenta uma peça musical inteira — gramática direta e barata para o motor trocar o mundo a cada seção sem efeito caro.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M090](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M090-trocar-o-mundo-a-cada-frase.md). Style: [STYLE-M090](../../BIBLIOTECA-DE-ESTILOS/STYLE-M090-capitulos-de-cor-e-linha.md). Técnica: [TECH-M090](../../BIBLIOTECA-DE-TECNICAS/TECH-M090-letras-que-dancam-antes-da-forma.md). Ideia original derivada: lyric visual de MPB em capítulos — cada seção da música ganha paleta fechada e vocabulário de forma próprio (disco no verso, linha caligráfica na ponte, fragmentos no refrão), com o título se montando de letras-forma na abertura e “fim” desenhado no fecho. Sem copiar paletas exatas, formas ou créditos da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral da fonte que oferece download, créditos no quadro identificando artista e compositor, inventário completo medido, contato 1 fps + 2 densas inspecionadas, cards e princípio produzidos. Limitações: cópia é a derivada oferecida (532×300, pillarbox) com cartões explicativos modernos e página de dicionário que não são de 1940 — separados na análise; sem escuta (muted), relação frase×capítulo é leitura visual, não sincronismo medido; licença não declarada, uso interno.
