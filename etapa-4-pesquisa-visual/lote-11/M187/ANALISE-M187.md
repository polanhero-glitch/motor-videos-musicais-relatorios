# M187 — The Chemical Brothers feat. Beck, “Wide Open” (2016), dir. Dom & Nic

Status: ANALISADA_COMPLETA (fonte oficial integral, passagem integral muted, contato 1 fps + 2 densas inspecionados). Território: D (motion design/visualizers/visual music/experimental). Nível de análise: profunda — sistema único e legível (transformação progressiva) em plano contínuo; referência central de metamorfose corporal. Pesquisa da Etapa 4 do motor de vídeos musicais — teste/validação de capacidade e absorção de referência, não edit para postar nem produto final.

## Identificação e acesso

- Obra: The Chemical Brothers feat. Beck, “Wide Open” (2016), dir. Dom & Nic.
- Fonte: https://www.youtube.com/watch?v=BC2dRkm8ATU — “The Chemical Brothers - Wide Open (Official Music Video) ft. Beck”, canal oficial The Chemical Brothers, upload em 2016-01-25.
- Consulta/download: 2026-12-14. Popularidade observada na fonte nessa data: 58.650.033 visualizações (metadados do download; número daquela consulta, não promessa atual).
- Cópia local de análise: 31.893.921 bytes, H.264/AAC, 1280×720, 25 fps, duração 331,07 s. Status: LOCAL_COMPLETO.
- SHA-256 da cópia: `c6aa028f85859af4a85c2cb3a95f1228a1d3a60130f5c063c8cde918ae07ec59`.
- Licença: nenhuma licença livre declarada localizada nos metadados do upload (campo de licença vazio). Download para análise interna não é licença nem autorização de reuso.

## Método

Pipeline da Etapa 4 (`pipeline.py`, `contato.py`, `passagem_integral.py` em `~/workspace/motor-validacao/etapa-4-lote11-D/`): inventário computacional de todos os frames (diff, luma, saturação), folha de contato a 1 fps e duas folhas densas a 2 fps inspecionadas visualmente, envelope de áudio medido sem escuta e passagem integral muted em velocidade normal com log JSON e capturas. Inventário computacional ≠ inspeção humana de cada frame: a cobertura integral é por medição; a inspeção visual é amostral densa. Sem escuta, não se afirma sincronismo fino entre imagem e som. Observação das folhas é separada de informação de terceiros, sempre marcada. Download público com yt-dlp até 720p só para análise interna, sem redistribuição; download não é licença. Na VM foi necessário `--no-check-certificates` por falha de cadeia TLS do proxy local — sem login, cookies, DRM, paywall ou contorno de bot-check.

## Inventário temporal (observado nas folhas + medido)

- ~0–25 s: galpão vazio com pilares amarelos, dançarina entra; título “WIDE OPEN” espaçado sobre a imagem (~2–6 s).
- ~25–45 s: aproximação, rosto em close, primeira perna já em malha vazada.
- ~45–85 s: dança em plano aberto entre pilares, pernas-rede.
- Densa 85–100 s: ela levanta a blusa e o torso é rede branca com formas vermelhas dentro; braço também vazado; câmera fecha e reabre sem corte.
- ~100–190 s: dança com pilares, chão, giros; tronco e braços cada vez mais vazados, roupa sólida.
- ~190–228 s: braços-rede em destaque, costas, giros.
- Densa 228–243 s: cabeça vira rede entre 228–230 s; corpo quase todo vazado, short rosa sólido; câmera recua.
- ~243–272 s: figura-rede dança longe, luz baixa, fade.
- ~272–331 s: créditos brancos sobre preto.
- Medição: 1 corte detectado (271,92 s); diff mediano 3,4, p90 10,55; saturação ~20% (dessaturado com acentos amarelo/rosa). Áudio (sem escuta): RMS mediano 0,203, silêncio 0,1%, 498 onsets — pulso contínuo medido, sem afirmar sincronismo com gestos.

## Técnica e sistema visual

Plano contínuo com VFX de substituição corporal progressiva. Informação de terceiros: direção de Dom & Nic, coreografia de Wayne McGregor, dançarina Sonoya Mizuno, VFX de The Mill. O sistema gráfico é a malha: células irregulares tipo Voronoi que mantêm a silhueta e deixam ver através. Frente a D anteriores, não é abstração nem desenho: é um corpo real cuja matéria muda de estado, e a câmera nunca corta para esconder o truque.

## Leitura

A regra é tão legível que cabe numa frase e sustenta 4,5 minutos: ela vai ficando vazada e continua dançando. Para o motor, a transferência forte é tipográfica — letra que perde o miolo seção a seção — e cenográfica: um só espaço, pilares/acentos fixos, transformação como único evento.

## Custo de reprodução no motor

Fotorealista: alto (tracking corporal, simulação de malha). Gráfico/tipográfico: baixo a médio — máscara vazada progressiva sobre letra ou silhueta desenhada é viável no motor e mantém a regra.

## Transferência sem copiar

- Style: [Corpo-rede em galpão dessaturado (M187)](../../BIBLIOTECA-DE-ESTILOS/STYLE-M187-corpo-rede-galpao.md)
- Technique: [Transformação membro a membro (M187)](../../BIBLIOTECA-DE-TECNICAS/TECH-M187-transformacao-membro-a-membro.md)
- Princípio: [Abrir é esvaziar (M187)](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M187-abrir-e-esvaziar.md)

## Veredito

Manter como referência D central de metamorfose progressiva em plano contínuo. Transferir a progressão e o esvaziamento, não a coreografia nem o corpo.

## Registro da passagem integral

Passagem integral muted em velocidade normal via player local (`player-passagem-integral-M187.html`), display :287, porta 8287. Log: `log-reproducao-integral-M187.json` (início/fim UTC, posição final, `ended`, amostras e eventos registrados pelo player). Capturas e folhas em `~/workspace/motor-validacao/etapa-4-lote11-D/evidencias/M187/` (contato 1 fps; densas 2 fps de 85–100 s e 228–243 s), copiadas também para `~/workspace/motor-validacao/etapa-4-lote11/evidencias/M187/`.

Registro medido: início 2026-12-14T14:35:20.391Z, fim 2026-12-14T14:42:55.639Z (UTC), duração do vídeo 331.07 s, posição final 331.07 s, `ended`=true, 453 amostras, eventos ['play', 'playing', 'pause', 'ended'], capturas programadas em [8, 53, 98, 143, 188, 233, 278, 323, 368, 413, 458] s. O tempo de parede foi maior que a duração do vídeo por contenção de CPU das frentes paralelas na VM (buffering do player); a posição final e o evento `ended` confirmam a passagem integral sem salto de conteúdo.
