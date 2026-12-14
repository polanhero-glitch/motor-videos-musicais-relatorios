# M166 — Rosana Urbes, *Guida* (2014)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: animação brasileira autoral em desenho no papel/aquarela ausente no corpus D (que tinha stop-motion de objetos M147, metamorfose pintada M148, matéria orgânica M149); sistema de metamorfose do traço e retorno da cor diretamente transferível a lyric video desenhado. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: curta-metragem brasileiro de animação 2D tradicional de Rosana Urbes (São Paulo, 2014), cerca de 8.000 desenhos feitos à mão segundo a descrição do upload da autora e fontes consultadas (Itaú Cultural: ficha "Guida (São Paulo, 2014)", direção/animação/design de Rosana Urbes). Arquivista de 30 anos de fórum passa a posar como modelo vivo.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=RenFPqH2CEw — "Guida", canal `Rosana Urbes` (a própria autora), publicado em 2016-11-08. Consulta e download em 2026-12-14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 132.188.109 bytes, 1280×720, 23,976 fps, 680,51 s (inventário: 680,43 s), codec h264, SHA-256 `412495c0c9596390fd873c37b6241d2b64e399ddbdf27a808aaa92abba87a03a`.
- Licença: nenhuma licença livre declarada no upload; download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 19.121 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente — obra premiada (Annecy/Anima Mundi, segundo descrição da autora) com audiência pequena no upload.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (680 thumbs) e densas a 2 fps de 430–445 s e 494–509 s, em `~/workspace/motor-validacao/etapa-4-lote10/evidencias/M166/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 16.314 frames decodificados, diff mediano 0,20, p90 4,40, máximo 73,36; 9.882 frames quase parados e 4.415 com diff > 2 — desenho que respira em holds longos, com rajadas de metamorfose. Limiar de corte 24,78 → 69 cortes candidatos; grupos diff ≥ 10 = 176 e diff ≥ 18 = 97. Luma médio 166,9 (papel claro dominante), saturação média 25,5%, RGB médio [186,9; 168,4; 145,3] — sépia de papel envelhecido. Envelope: RMS mediano 0,0603, p95 0,1685, máximo 0,4064, silêncio 11,7%, 87 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–25 s** — créditos/apoios sobre folhas de desenho que se acumulam e deslizam; estudos de figura em lápis e aquarela colorida (18–20 s).
- **26–90 s** — abertura desenhada: figura feminina em sépia sobre papel vazio, metamorfoses de linha (49–71 s), quarto desenhado que se monta ao redor dela (77–90 s).
- **91–98 s** — título "Guida" escrito à mão, letra a letra, sobre papel creme.
- **99–179 s** — rotina em sépia: banheiro/espelho (108–119 s), vestir-se, ônibus/rua com passageiros desenhados (150–179 s, diff mediano dos blocos 150–165 s entre 2,28 e 3,60, trecho de maior movimento contínuo).
- **180–248 s** — arquivo do fórum: pilhas de papel como arquitetura (180–206 s), bolo "30 ANOS DE FÓRUM" (214–216 s), foto antiga, jornal com anúncio de modelo vivo circulado em vermelho (237–239 s), devaneio em nuvem (243–245 s).
- **249–347 s** — casa em sépia: banho de pés, sofá, TV antiga, espelho oval (310–321 s), guarda-roupa e biombo (324–347 s); blocos majoritariamente com diff mediano ≤ 0,3.
- **348–429 s** — aula de desenho: sala em branco que ganha cavaletes, quadros e alunos (348–399 s), pose de modelo e olhares da turma (400–429 s).
- **430–462 s** — metamorfose livre (densa 430–445 s): violinista que vira nuvem/livro/borboletas, figuras dançando sobre o papel sem cenário.
- **463–518 s** — cavaletes com os desenhos dela (463–493 s); rosto que perde a cor, vira nuvem e figura de guarda-chuva que sobe (494–509 s, densa); rua em aquarela colorida (509–518 s).
- **519–680,5 s** — créditos finais sobre a mesa de desenhos: mão, xícara, folhas que se acumulam e viram arquivo; blocos 610–665 s com diff mediano 1,29–4,23 (folhas em movimento contínuo).

Hipótese (não observação): correspondência cena↔trilha/narração não é afirmada sem escuta; a leitura "cor volta ao corpo" é interpretação do sistema visual observado (sépia da rotina × aquarela das sequências de desejo/arte), não declaração da autora.

## Técnica/visual

Sistema: um só material — lápis/aquarela sobre papel — faz cenário, personagem, título e créditos; a linha metamorfoseia sem corte (corpo→nuvem→livro→figura), o cenário se desenha ao redor da personagem e a cor funciona como estado emocional (sépia = rotina/arquivo; aquarela saturada = desejo/arte/rua final). Holds longos (diff mediano 0,20) com rajadas de redesenho. O que ensina ao corpus: distinto da metamorfose pintada sobre arquitetura real (M148) e do objeto substituto (M147) — aqui a matéria é o papel e a transição é o próprio traço se refazendo.

## Leitura humanizada

A personagem é feita da mesma folha que o arquivo onde trabalha — e é desenhando/posando que ela ganha cor. Para o motor, é o modelo de lyric em que a letra nasce como caligrafia no papel e a palavra metamorfoseia na coisa que nomeia, sem efeito por cima: o desenho é a transição.

## Custo de reprodução no motor

**Alto** para o traço autoral quadro a quadro (8.000 desenhos é trabalho de animador, não de render); **médio** para o sistema transferível — textura de papel, linha que se redesenha (stroke animado com jitter de mão), metamorfose por interpolação de contornos e rampa sépia→cor por seção são implementáveis com materiais próprios. Justificativa: o custo está na mão, não na computação.

## Transferência (sem copiar)

- Estilo: [STYLE-M166-lapis-aquarela-sepia.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M166-lapis-aquarela-sepia.md)
- Técnica: [TECH-M166-metamorfose-desenho-papel.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M166-metamorfose-desenho-papel.md)
- Princípio: [PRINCIPIO-M166-cor-volta-ao-corpo.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M166-cor-volta-ao-corpo.md)

Aplicação original: papel texturizado próprio, retrato/lugar em linha que se redesenha, letra caligráfica que metamorfoseia no objeto do verso e cor que entra por seção da canção. Não copiar personagem, desenhos, paleta exata nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade de desenho/metamorfose de traço), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (680,51 s), sistema visual distinto no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (sem escuta; técnica de produção é descrição da autora/fontes).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :166, porta 8166), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T13:42:59.066Z, fim 2026-12-14T13:54:22.500Z, duração 680.507 s, posição final 680.507 s, ended=True, 683 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 680.507 s, ended em 680.507 s. Primeira tentativa, sob contenção de CPU com as demais passagens, estourou o timeout de 900 s do script sem registrar `ended` (capturas até os créditos) e foi repetida isolada; vale este log da repetição. Capturas periódicas da tela em `evidencias/M166/capturas-passagem-integral-M166.jpg`; log completo em `log-reproducao-integral-M166.json` e player em `player-passagem-integral-M166.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
