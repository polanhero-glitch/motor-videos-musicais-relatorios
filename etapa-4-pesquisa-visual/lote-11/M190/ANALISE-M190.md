# M190 — Jon Hopkins, “Emerald Rush” (2018), dir. Robert Hunter e Elliot Dear

Status: ANALISADA_COMPLETA (fonte oficial integral, passagem integral muted, contato 1 fps + 2 densas inspecionados). Território: D (motion design/visualizers/visual music/experimental). Nível de análise: média-profunda — sistema claro (jornada guiada por luz + matéria química) em obra curta; esforço proporcional. Pesquisa da Etapa 4 do motor de vídeos musicais — teste/validação de capacidade e absorção de referência, não edit para postar nem produto final.

## Identificação e acesso

- Obra: Jon Hopkins, “Emerald Rush” (2018), dir. Robert Hunter e Elliot Dear.
- Fonte: https://www.youtube.com/watch?v=4sk0uDbM5lc — “Jon Hopkins - Emerald Rush (Official Video)”, canal oficial Jon Hopkins, upload em 2018-03-06.
- Consulta/download: 2026-12-14. Popularidade observada na fonte nessa data: 4.702.492 visualizações (metadados do download; número daquela consulta, não promessa atual).
- Cópia local de análise: 12.310.060 bytes, H.264/AAC, 1280×720, 25 fps, duração 202,29 s. Status: LOCAL_COMPLETO.
- SHA-256 da cópia: `e5b7f5f4207ed2cf00a7be98894fd98f79b6ff3c10c6869974e1c6984f12b14a`.
- Licença: nenhuma licença livre declarada localizada nos metadados do upload (campo de licença vazio). Download para análise interna não é licença nem autorização de reuso.

## Método

Pipeline da Etapa 4 (`pipeline.py`, `contato.py`, `passagem_integral.py` em `~/workspace/motor-validacao/etapa-4-lote11-D/`): inventário computacional de todos os frames (diff, luma, saturação), folha de contato a 1 fps e duas folhas densas a 2 fps inspecionadas visualmente, envelope de áudio medido sem escuta e passagem integral muted em velocidade normal com log JSON e capturas. Inventário computacional ≠ inspeção humana de cada frame: a cobertura integral é por medição; a inspeção visual é amostral densa. Sem escuta, não se afirma sincronismo fino entre imagem e som. Observação das folhas é separada de informação de terceiros, sempre marcada. Download público com yt-dlp até 720p só para análise interna, sem redistribuição; download não é licença. Na VM foi necessário `--no-check-certificates` por falha de cadeia TLS do proxy local — sem login, cookies, DRM, paywall ou contorno de bot-check.

## Inventário temporal (observado nas folhas + medido)

- ~0–20 s: ponto de luz no preto, matéria verde, títulos espaçados, rosto de cabeça para baixo — abertura como mergulho.
- ~20–52 s: floresta de troncos verticais, menino de capuz andando, riscos vermelhos entre árvores, silhuetas.
- Densa 52–67 s: casulo ciano luminoso no galho, menino cutuca com vara, inseto brilhante sai e voa, ele segue; máscara/rosto surge entre troncos.
- ~67–92 s: inseto com rosto, olho em close, voo sobre o chão da floresta, partículas de luz.
- ~92–128 s: caverna de cristais verde-azulados, reflexos do rosto nos cristais, feixes de luz.
- ~128–135 s: mãos, braços abertos, queda começa.
- Densa 135–150 s: queda dentro de vórtice de matéria roxa/verde/azul, personagem pequeno girando no centro.
- ~150–182 s: matéria azul/rosa, corpo luminoso, estrela/inseto de luz no escuro.
- ~182–202 s: retorno à floresta, menino entre troncos, fade para preto.
- Medição: 22 cortes detectados, diff mediano 1,14, p90 5,11; saturação ~45–65% nos trechos de matéria. Áudio (sem escuta): RMS mediano 0,153, silêncio 6,0%, 430 onsets — sem afirmar sincronismo fino.

## Técnica e sistema visual

Animação desenhada chapada combinada a matéria fluida (química filmada de perto, segundo terceiros) tratada como paisagem/nebulosa. A paleta verde-azulada unifica os dois materiais e o letterbox concentra a imagem. Frente a D anteriores, o diferencial é a costura desenho × matéria real com um motivo luminoso único guiando a leitura.

## Leitura

Referência de contemplação com estrutura: luz pequena, espaços crescentes, queda, retorno. Para o motor, interessa o motivo-guia e o fundo-matéria; a letra espaçada nos respiros também é um gesto transferível e barato.

## Custo de reprodução no motor

Médio: desenho chapado é viável; matéria fluida convincente pede captura macro ou simulação. Versão gráfica (tinta digital, gradientes vivos) mantém a regra com custo baixo.

## Transferência sem copiar

- Style: [Floresta verde-azulada com luz-guia (M190)](../../BIBLIOTECA-DE-ESTILOS/STYLE-M190-floresta-verde-azulada.md)
- Technique: [Matéria química como paisagem (M190)](../../BIBLIOTECA-DE-TECNICAS/TECH-M190-materia-quimica-como-paisagem.md)
- Princípio: [Seguir a luz pequena (M190)](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M190-seguir-a-luz-pequena.md)

## Veredito

Manter como referência D de jornada guiada por luz e matéria como paisagem. Transferir motivo-guia, paleta e queda; não copiar personagem nem inseto.

## Registro da passagem integral

Passagem integral muted em velocidade normal via player local (`player-passagem-integral-M190.html`), display :290, porta 8290. Log: `log-reproducao-integral-M190.json` (início/fim UTC, posição final, `ended`, amostras e eventos registrados pelo player). Capturas e folhas em `~/workspace/motor-validacao/etapa-4-lote11-D/evidencias/M190/` (contato 1 fps; densas 2 fps de 52–67 s e 135–150 s), copiadas também para `~/workspace/motor-validacao/etapa-4-lote11/evidencias/M190/`.

Registro medido: início 2026-12-14T14:35:20.496Z, fim 2026-12-14T14:40:18.854Z (UTC), duração do vídeo 202.29 s, posição final 202.29 s, `ended`=true, 296 amostras, eventos ['play', 'playing', 'pause', 'ended'], capturas programadas em [8, 53, 98, 143, 188, 233, 278] s. O tempo de parede foi maior que a duração do vídeo por contenção de CPU das frentes paralelas na VM (buffering do player); a posição final e o evento `ended` confirmam a passagem integral sem salto de conteúdo.
