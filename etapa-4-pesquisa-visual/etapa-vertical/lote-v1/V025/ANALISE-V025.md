# V025 — Animação de interface do Spotify (Clouds Creation Studio) — motion/interface vertical (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — motion design de interface (17,6 s): esfera verde que vira waveform, barras que ocupam a altura, logo que se desenha, playlist que sobe e personagem linear de fones, tudo dentro da moldura de um telefone vertical. Categoria da frente: motion/interface/experimental vertical. Sem duplicar obra/editor do corpus M001–M250/extras (grep por "clouds_creationstudio" sem hits).

## Identificação e acesso
- Obra: animação não-oficial da interface do Spotify publicada por **@clouds_creationstudio (Clouds Creation Studio)**; legenda declara o desafio de animar a interface com transições limpas e micro-interações em After Effects, mantendo o design original. **Confiança de autoria: ALTA para a animação** (conta do estúdio + processo declarado); marca/interface do Spotify são de terceiro, sem licença demonstrada — peça de portfólio, não peça oficial.
- Fonte direta: https://www.instagram.com/reel/DbFa0kZhzTk/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-07-22 (upload_date dos metadados, ano conferido). **Status: LOCAL_COMPLETO** (duração do contêiner/áudio 17,578 s; stream de vídeo 17,542 s — ver nota de duração abaixo). Vídeo **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada (inclui a marca exibida). Download não é licença.
- Arquivo: 1080×1920 (**9:16**), 24 fps, VP9, 421 frames, SHA-256 `6ba21724e61fd85b460df5178ebc9b391cbe2032666396a8a1abe4f43fff2ead`.
- **Nota de duração (correção pós-auditoria, conferida com ffprobe em 2026-12-14):** stream de vídeo VP9 = 421 frames a 24 fps = **17,541667 s** (time_base 1/12288); stream de áudio AAC = **17,578005 s** (time_base 1/44100); duração do contêiner = **17,578005 s**, que é o valor reportado pelo player no log de passagem. A divergência 17,578 × 17,542 não é erro de transcrição: são duas medidas distintas do mesmo arquivo. Convenção alinhada em análise, índice, log e síntese: duração citada = contêiner **17,578 s**, com o stream de vídeo nominal de 17,542 s declarado ao lado.
- **Vertical (medição): FORTE.** Área ativa a 1 fps (18 amostras): altura ativa mediana 96%, máxima 100% (mínima 0% no fade final); cropdetect `1080:1920:0:0` em 11 amostras e `1080:1862:0:0` em 5 — sem letterbox. Exemplos: 1,5 s y 0,00–0,97 (97,2% da altura); 11,5 s y 0,00–0,98 (98,1%). A moldura do telefone ocupa quase toda a altura do quadro e os eventos principais (queda da esfera, barras verticais, playlist subindo, personagem em pé) acontecem ao longo do eixo vertical. Não é screen recording nem horizontal em canvas: é interface desenhada para a coluna.
- Popularidade observada em 2026-12-14: 5 curtidas, 1 comentário (metadados públicos; visualizações não expostas). Alcance mínimo não rebaixa a técnica; popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (18), **4 fps 100%** (70), **8 fps em 3 janelas** (0,0–2,5; 7,0–9,5; 13,5–16,0 s — 60) e **12 fps em microevento** (11,2–12,7 s, 18; justificativa: a revelação da palavra "Spotify" letra a letra a partir do símbolo é rápida e precisava de antes/durante/depois fino) + 2 crops (4,0 s e 12,5 s). **Total gerado e inspecionado: 168 thumbs** (manifesto amostragem-E.json). Inventário computacional dos 421 frames é medição separada; sem escuta de áudio — relação waveform/batida é representação visual, não sincronismo medido.

## Inventário temporal (observado/medido)
- Diff mediano 1,37, p90 4,4 — movimento suave e contínuo, poucos picos; 2 cortes candidatos (7,92 s, barras→telefone com logo; 14,38 s, playlist→desenho linear). Áudio (medição, sem escuta): RMS mediano 0,208, silêncio 0,6%, 14 onsets.
1. **0–3,75 s — esfera que cai e estica.** Fundo verde-escuro; uma esfera luminosa entra em arco (0,5–0,88 s), quica e achata na base da moldura do telefone (1,25–1,88 s, janela 8 fps), depois estica para cima como coluna de luz até o topo (2,0–2,75 s) e cai de novo em gota (3,0–3,5 s). A altura inteira é o palco da física.
2. **3,75–7,0 s — waveform viva.** A gota explode numa waveform de barras arredondadas que pulsa no centro da moldura (3,75–6,75 s; crop de 4,0 s mostra barras com brilho suave sobre o verde-escuro).
3. **7,0–7,92 s — barras tomam a altura.** As barras crescem até preencher a moldura de cima a baixo (7,0–7,88 s, janela 8 fps) — o momento mais vertical da peça: a interface vira cortina de luz.
4. **7,92–11,0 s — logo se desenha.** Corte para telefone preto; círculo verde cresce no centro (7,92–8,38 s) e os três arcos do símbolo são desenhados um a um (8,5–9,38 s), depois o símbolo encolhe com brilho (10,25–10,75 s).
5. **11,0–12,9 s — palavra revelada.** A 12 fps: "otify" aparece ao lado do símbolo (11,20 s) e a palavra se completa letra a letra até "Spotify" (11,45 s), estabilizando no centro da tela (11,62–12,62 s; crop de 12,5 s mostra moldura, notch e logo nítidos).
6. **12,9–14,38 s — playlist sobe.** A tela escurece e uma lista de faixas sobe de baixo para cima dentro do telefone (13,0–14,25 s, janela 8 fps), com capas, títulos e pontos verdes — interface realista em rolagem vertical.
7. **14,38–17,58 s — personagem linear e fecho.** Corte para desenho de linha branca que se traça: rosto de fones (14,62–14,88 s), corpo em pé segurando celular com notas musicais (15,0–15,38 s), texto "Every mood has a soundtrack. Find yours on Spotify." no topo (15,38–15,88 s), logo embaixo (16,25 s) e fade-out (16,75–17,58 s). Topo = texto, meio = personagem, base = logo: empilhamento vertical clássico de cartaz.

## Análise de movimento por evento
- **Morfose contínua de objeto:** esfera → coluna de luz → gota → waveform → cortina de barras → círculo do logo. Antes/durante/depois a 8 fps mostram que quase nunca há corte: um elemento se transforma no próximo, guiando o olho pela coluna.
- **Micro-interações declaradas e visíveis:** quique com achatamento (squash), esticamento (stretch), desenho de arcos, revelação de letras, rolagem de lista — repertório de UI motion, não de lyric video.
- **Moldura como palco:** o telefone é simultaneamente objeto, janela e justificativa do 9:16; o fundo externo verde-escuro separa a moldura do quadro sem competir.
- **Tracking:** não há footage; nada a rastrear. Não chamar de tracking.

## Técnica/visual
- Paleta restrita: verde luminoso sobre verde-escuro/preto, branco só no fecho linear.
- Brilho suave (glow) nos elementos de luz; interface finalista com notch, capas e tipografia realista.
- Ritmo de portfólio: cada ideia dura 2–4 s e entrega para a próxima sem pausa morta (exceto a sustentação do logo, 11,6–12,9 s).

## Leitura humanizada
Sensação de propaganda boa de streaming: uma gotinha de luz aprende a ser música, vira logo, vira playlist e termina num bonequinho feliz de fones. Gancho: a esfera caindo e quicando nos primeiros 2 s. Momento memorável: as barras crescendo até virarem cortina de luz na altura inteira (7,5 s). Defeitos: sustentação longa do logo parado, playlist rápida demais para ler, e dependência total de uma marca conhecida — sem o Spotify, a peça perde metade do sentido.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-V025-objeto-que-vira-interface](../../principios/PRINCIPIO-V025-objeto-que-vira-interface.md). Style: [STYLE-V025-verde-interface-telefone](../../estilos/STYLE-V025-verde-interface-telefone.md). Técnica: [TECH-V025-morfose-esfera-waveform-logo](../../tecnicas/TECH-V025-morfose-esfera-waveform-logo.md). Ideia original: no motor, um objeto luminoso próprio que sofre morfose contínua (esfera→waveform→símbolo→lista→personagem) dentro de uma moldura vertical, sem reutilizar marca, interface ou textos desta obra.

## Veredito
**ANALISADA_COMPLETA** (motion/interface vertical, portfólio não-oficial declarado). **Vertical 9:16 de verdade: SIM, FORTE** (medição acima; arquivo 1080×1920). Limitações: sem escuta; marca de terceiro sem licença.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-V025.json` (ended=true, posição final 17,578 s = duração do contêiner (stream de vídeo: 17,542 s)). Inspeção: contato 18 + 4 fps 70 + 8 fps 60 + 12 fps 18 + 2 crops = 168 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V025/`.
