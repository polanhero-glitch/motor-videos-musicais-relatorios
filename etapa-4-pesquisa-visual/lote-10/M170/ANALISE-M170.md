# M170 — Robert Löbel, *Wind* (2013)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: médio** — justificativa: motion design de regra única (vento/inclinação) com sistema gráfico claríssimo e custo baixo de reprodução, mas obra curta e sem música de canção; esforço proporcional com contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: curta alemão de animação de Robert Löbel (roteiro, direção, design e animação; sound design de David Kamp; partículas de Jochen Weidner), projeto de graduação da HAW Hamburg, 2013, segundo créditos do upload e catálogo consultado (AG Kurzfilm: Alemanha, 2013, 4'00"). Moradores de uma região ventosa adaptaram a vida inteira ao vento.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=_hDVd3-kR7A — "Wind", canal `Filmbilder & Friends` (estúdio/distribuidora de animação), publicado em 2021-09-13. Autor é Robert Löbel; uploader não é o autor — distinção registrada. A página original do autor no Vimeo (2013) foi localizada em busca; a fonte pública descarregável sem login usada é o upload da distribuidora. Consulta e download em 2026-12-14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 17.583.324 bytes, 1280×720, 25 fps, 229,06 s (inventário: 229,00 s), codec AV1 (a tentativa de baixar a variante h264 do mesmo upload devolveu HTTP 403; manteve-se a AV1 do mesmo upload oficial, sem recorrer a cópia de terceiro), SHA-256 `997885ebd5568deff72197092efebb9b422386189c573fa2256b4f3f2b866c58`.
- Licença: nenhuma licença livre declarada no upload (fontes consultadas indicam direitos reservados do autor); download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 242.390 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (229 thumbs) e densas a 2 fps de 79–94 s e 145–160 s, em `~/workspace/motor-validacao/etapa-4-lote10/evidencias/M170/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame.

## Inventário temporal (observado/medido)

Medição geral: 5.725 frames decodificados, diff mediano 0,02, p90 5,51, máximo 190,51; 3.304 frames quase parados e 1.538 com diff > 2 — quadros flat quase parados com gags de movimento. Limiar de corte 33,47 → 29 cortes candidatos; grupos diff ≥ 10 = 80 e diff ≥ 18 = 49. Luma médio 170,8 (fundo claro), saturação média 7,9% (a menor da frente — paleta terrosa dessaturada), RGB médio [176,1; 171,5; 164,8]. Envelope: RMS mediano 0,0596, p95 0,2091, máximo 0,4360, silêncio 9,1%, 19 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–13 s** — título "WIND" soprado sobre fundo claro; pernas gigantes inclinadas atravessando o quadro (4–7 s).
- **14–35 s** — vila de casas baixas e inclinadas em fileira, moradores saindo contra o vento (14–35 s).
- **36–62 s** — gags de adaptação: figura com carga inclinada, guarda-chuva/pipa arrastados pelo vento (48–62 s).
- **63–78 s** — garçom inclinado servindo mesa que também inclina; jornal voando (63–78 s).
- **79–94 s** — fila de trabalhadores carregando sacos enormes inclinados, multiplicando até virar friso (densa 79–94 s).
- **95–118 s** — carro, cachorro na coleira voando (96–102 s), pingue-pongue contra o vento com fileira de mesas (103–118 s).
- **119–144 s** — urso/animal inclinado, criança com pipa, pés fincados e placas (119–144 s).
- **145–167 s** — descida ao subsolo escuro (densa 145–160 s): máquina de ventiladores/turbinas que produz o vento (153–167 s); blocos 145–160 s com luma 32,1–49,6, os mais escuros.
- **168–204 s** — retorno à superfície: cadeiras e moradores inclinados, mesa de jantar, casas e turbinas em operação (168–204 s).
- **205–229,1 s** — créditos manuscritos sobre fundo claro com folhas sopradas (205–228 s) e desvanecimento.

Hipótese (não observação): a máquina subterrânea como "causa" do vento é leitura visual da sequência; correspondência som↔gag não é afirmada sem escuta.

## Técnica/visual

Sistema: uma regra física única — tudo inclina contra um vento constante da esquerda para a direita — aplicada a corpo, casa, mesa, cachorro, esporte e arquitetura, em flat design terroso de fundo claro; a repetição em fileira/friso transforma a regra em ritmo e a revelação da máquina (145–167 s) fecha o sistema como piada causal. O que ensina ao corpus: distinto do loop mínimo de McLaren (M068) e da palavra que orbita (M088) — aqui a restrição é um campo de força que organiza mundo, personagem e gag, modelo direto de motion design por regra.

## Leitura humanizada

Ninguém luta contra o vento: a vida inteira foi desenhada inclinada. Para o motor, é a prova de que uma regra só, aplicada sem exceção a letra, retrato e cenário, cria mundo reconhecível em segundos — e a letra pode inclinar, voar e se fincar como os moradores.

## Custo de reprodução no motor

**Baixo**: formas flat próprias, inclinação/skew por campo de força, repetição em fileira, partículas de folhas e gags por keyframe simples são implementáveis sem simulação pesada. Justificativa: o custo está no design de personagens/cenário e no timing dos gags, não na computação.

## Transferência (sem copiar)

- Estilo: [STYLE-M170-vila-inclinada-vento.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M170-vila-inclinada-vento.md)
- Técnica: [TECH-M170-regra-unica-inclinacao.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M170-regra-unica-inclinacao.md)
- Princípio: [PRINCIPIO-M170-restricao-vira-mundo.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M170-restricao-vira-mundo.md)

Aplicação original: campo de força próprio (vento, gravidade, maré, ímã) aplicado a tipografia, retrato e cenário flat originais, com revelação causal no fim. Não copiar personagens, vila, gags, paleta exata nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade de regra única/campo de força), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (229,06 s), sistema visual distinto no corpus, evidências proporcionais ao nível médio (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (uploader ≠ autor; variante h264 do mesmo upload devolveu 403 e manteve-se a AV1 oficial; sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :170, porta 8170), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T13:33:42.345Z, fim 2026-12-14T13:38:48.022Z, duração 229.065 s, posição final 229.065 s, ended=True, 305 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 229.065 s, ended em 229.065 s. Capturas periódicas da tela em `evidencias/M170/capturas-passagem-integral-M170.jpg`; log completo em `log-reproducao-integral-M170.json` e player em `player-passagem-integral-M170.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
