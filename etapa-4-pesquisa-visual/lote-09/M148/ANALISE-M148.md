# M148 — Blu, *Muto* (2008, música de Andrea Martignoni)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: intermediário** — justificativa: obra longa (446,2 s na cópia, com cartões e cauda preta) de sistema único e contínuo (metamorfose pintada sobre arquitetura); contato integral + 2 densas cobrem o sistema sem inflar evidência repetida. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Muto*, curta de animação pintada em paredes públicas de Blu, feito em Buenos Aires e Baden segundo a descrição do upload, com música de Andrea Martignoni e assistência de Sibe. Produzido entre 2007 e 2008 segundo as fontes consultadas; publicado em 2008.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=uuGaqLT-gO4 — "MUTO a wall-painted animation by BLU", canal `notblu`, publicado em 2008-05-09, descrição com créditos e site do artista. Uploader é o canal do artista segundo a descrição; autoria da música distinta da animação. Consulta e download em 2026-12-13/14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 32.912.561 bytes, 640×480, 8 fps, 446,19 s (inventário: 446,13 s), codec AV1, SHA-256 `acf1673c1246cdd0f546719d8edff1b67c430dfdcf61cc794fe955ec3510d23a`. O conteúdo animado vai até ~400 s, créditos até ~412 s e há cauda preta até 446 s na cópia.
- Licença: a própria obra abre com cartão de licença Creative Commons desenhado à mão (0–9,5 s, densa 0–15 s): ícones de atribuição, não-comercial e sem modificação, com texto permitindo copiar/distribuir/exibir para fins não comerciais e proibindo modificação sem permissão do autor. É a licença declarada na obra; uso aqui é análise interna, sem redistribuição nem modificação da obra.
- Popularidade: 12.810.368 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (446 thumbs) e densas a 2 fps de 0–15 s e 180–195 s, em `~/workspace/motor-validacao/etapa-4-lote9/evidencias/M148/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 3.569 frames decodificados a 8 fps, diff mediano 24,44, p90 44,1, máximo 166,31; 538 frames quase parados (cartões e cauda preta) e 2.985 com diff > 2. Limiar de corte 67,77 → só 15 cortes candidatos (30,500; 63,000; 112,000; 122,250; 145,125; 146,250; 181,375; 200,375; 218,375; 239,625; 316,125; 324,000; 343,375; 395,875; 399,875 s), contra 1.014 grupos diff ≥ 10 — praticamente todo frame muda (pintura nova, luz e trânsito reais), mas a continuidade é de metamorfose, não de montagem. Luma médio 102,3, saturação média 17,5%, RGB médio [102,7; 103,0; 101,1] — quase monocromático. Envelope: RMS mediano 0,0498, p95 0,3096, máximo 0,6213, silêncio 23,2%, 255 onsets pelo critério do pipeline, sem escuta; onsets concentrados até ~386 s, coerente com o fim do conteúdo animado.

Blocos observados nas folhas (timestamps da cópia):

- **0–23 s** — cartão de licença Creative Commons desenhado (0–9,5 s, densa 0–15 s), preto com marca pequena (10–11 s) e título "MUTO" branco manuscrito sobre preto (12–20 s); blocos iniciais com diff mediano 0.
- **24–59 s** — rua e muro de tijolo; figura branca nasce da parede e anda deixando rastro caiado, com letras de grafite verde ao fundo (36–59 s). Corte medido a 30,500 s.
- **60–95 s** — parede com grafite vermelho/preto e figuras que se multiplicam e se ocluem; chão pintado com mancha azul (79–83 s) e calçada como superfície (84–95 s). Corte medido a 63,000 s.
- **96–131 s** — muro longo com multidão de figuras, cubos e grade geométrica que cresce sobre a parede (108–119 s); árvore e sombra reais atravessam o desenho.
- **132–167 s** — elefante desenhado, portas/portões como molduras (147–155 s) e interior de ruína caiada com figura pequena (156–167 s).
- **168–195 s** — parede-ruína onde letras de grafite ("RIFA...", "CRISTINA" legíveis em parte) são atravessadas pela figura: ela sai de uma mancha negra sob as letras e caminha até pernas gigantes (180–195 s, densa 180–195 s) — tipografia preexistente como cenário e obstáculo, com oclusão real. Corte medido a 181,375 s.
- **196–239 s** — empena inteira pintada: pernas gigantes, rosto/casa desenhados na parede (216–235 s) e planta real no canto (236–239 s); escala absurda entre figura e arquitetura.
- **240–299 s** — interior cinza lavado: criaturas, cacho de círculos, multidão de cabeças e esqueletos em pé (240–287 s), figuras velhas encurvadas (288–299 s); blocos 250–290 s mais claros (luma 150,6–182,0).
- **300–343 s** — velho de óculos em interior com janela, figura-aranha de cadeira no teto e paredes (300–339 s) e saída para terreno baldio (340–343 s). Cortes medidos a 316,125; 324,000; 343,375 s.
- **344–400 s** — muro de concreto com figuras pequenas repetidas (344–371 s), mancha negra que cresce e vira rosto (372–383 s), parede branca com marca/assinatura (384–400 s).
- **401–446,2 s** — créditos brancos sobre preto (401–412 s) e cauda preta longa da cópia (413–446 s; blocos com diff mediano 0 e luma 0,4).

Hipótese (não observação): a ordem exata das locações (Buenos Aires × Baden) e a correspondência gesto↔som não são afirmadas; afirma-se o sistema de caiar/metamorfosear sobre superfícies reais.

## Técnica/visual

Sistema: superfície real caiada como página, desenho a carvão que anda porque o quadro anterior é apagado deixando fantasma, figura-herói que atravessa arquitetura, grafite e letras preexistentes como oclusão, e escala variável até a empena inteira. O que ensina ao corpus: tracking/oclusão tipográfica no espaço real e rastro como memória do movimento, distinto de silhueta binária (M070), capa animada (M089), loop de palavra (M088) e colagem de papel (M127); a tipografia aqui não é aplicada sobre a imagem, ela já estava na parede.

## Leitura humanizada

*Muto* é um desenho que precisa da cidade para existir: cada passo apaga o anterior e a parede guarda o fantasma. Quando a figurinha atravessa as letras do grafite e fica minúscula diante das pernas da empena, a escala vira piada e melancolia ao mesmo tempo. Para o motor, é a prova de que foto de muro real + desenho com rastro + palavra que anda produz motion com lugar, sem cenário 3D.

## Transferência (sem copiar)

- Estilo: [STYLE-M148-parede-branca-que-anda.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M148-parede-branca-que-anda.md)
- Técnica: [TECH-M148-metamorfose-pintada-arquitetura.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M148-metamorfose-pintada-arquitetura.md)
- Princípio: [PRINCIPIO-M148-apagar-e-o-proximo-quadro.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M148-apagar-e-o-proximo-quadro.md)

Aplicação original: letra desenhada sobre foto de muro real do lugar da canção, palavra andando e sendo caiada verso a verso com fantasma legível, ocluída por janela/poste e respeitando quinas. Não copiar figuras, muros, assinatura nem a música. Isto é referência de pesquisa para o motor (teste/validação de capacidade de tipografia sobre superfície real com oclusão e rastro), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (446,19 s, incluindo cartões, créditos e cauda preta declarada), sistema visual distinto no corpus, evidências proporcionais ao nível intermediário (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (640×480 a 8 fps, locações exatas de terceiros, sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :248, porta 9148), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T02:36:58.553Z, fim 2026-12-14T02:47:40.630Z, duração 446.195 s, posição final 446.195 s, ended=True, 642 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 446.195 s, ended em 446.195 s. Capturas periódicas da tela em `evidencias/M148/capturas-passagem-integral-M148.jpg`; log completo em `log-reproducao-integral-M148.json` e player em `player-passagem-integral-M148.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
