# M188 — Aphex Twin, “T69 Collapse” (2018), vídeo de Weirdcore

Status: ANALISADA_COMPLETA (fonte oficial integral, passagem integral muted, contato 1 fps + 2 densas inspecionados). Território: D (motion design/visualizers/visual music/experimental). Nível de análise: profunda — sistema de regimes de matéria digital com risco fotossensível; exige leitura cuidadosa do que transferir e do que travar. Pesquisa da Etapa 4 do motor de vídeos musicais — teste/validação de capacidade e absorção de referência, não edit para postar nem produto final.

## Identificação e acesso

- Obra: Aphex Twin, “T69 Collapse” (2018), vídeo de Weirdcore.
- Fonte: https://www.youtube.com/watch?v=SqayDnQ2wmw — “Aphex Twin - T69 Collapse”, canal oficial Aphex Twin, upload em 2018-08-07.
- Consulta/download: 2026-12-14. Popularidade observada na fonte nessa data: 5.840.448 visualizações (metadados do download; número daquela consulta, não promessa atual).
- Cópia local de análise: 84.801.655 bytes, H.264/AAC, 1280×720, 25 fps, duração 318,81 s. Status: LOCAL_COMPLETO.
- SHA-256 da cópia: `30895bc311a924c3f2105e7344582c36e3eb69e70ee44af4bbc6bc420a4938b3`.
- Licença: nenhuma licença livre declarada localizada nos metadados do upload (campo de licença vazio). Download para análise interna não é licença nem autorização de reuso.

## Método

Pipeline da Etapa 4 (`pipeline.py`, `contato.py`, `passagem_integral.py` em `~/workspace/motor-validacao/etapa-4-lote11-D/`): inventário computacional de todos os frames (diff, luma, saturação), folha de contato a 1 fps e duas folhas densas a 2 fps inspecionadas visualmente, envelope de áudio medido sem escuta e passagem integral muted em velocidade normal com log JSON e capturas. Inventário computacional ≠ inspeção humana de cada frame: a cobertura integral é por medição; a inspeção visual é amostral densa. Sem escuta, não se afirma sincronismo fino entre imagem e som. Observação das folhas é separada de informação de terceiros, sempre marcada. Download público com yt-dlp até 720p só para análise interna, sem redistribuição; download não é licença. Na VM foi necessário `--no-check-certificates` por falha de cadeia TLS do proxy local — sem login, cookies, DRM, paywall ou contorno de bot-check.

## Inventário temporal (observado nas folhas + medido)

- Densa 0–15 s: preto, ramificações de pontos brancos, texto ASCII fragmentado, blocos ciano, barras vermelhas horizontais, campos laranja — interface/terminal como imagem.
- ~15–26 s: código e barras continuam, primeiros fragmentos de imagem fotográfica.
- ~26–115 s: cidade em fotogrametria/nuvem de pontos, ruas e fachadas com texto embutido, câmera que atravessa e gira; cores instáveis, trechos vermelhos/amarelos.
- ~115–195 s: paisagem CGI de rochas/cristais derretidos, céu com nuvens, matéria orgânica e mineral se misturando.
- ~195–198 s: preto quase total (bloco medido diff 0,04) — pausa real no meio do excesso.
- ~198–265 s: vórtice colorido, campos verdes vistos de cima, cidade aérea que se dobra.
- Densa 265–280 s: logo em neon amarelo/ciano morfando — anel, estrela, pentágono, raios RGB — sobre fundo escuro.
- ~280–318 s: geometria neon e túneis de luz; copyright Warp Records no fecho (~317 s).
- Medição: diff mediano 22,7, p90 45,37, 11 cortes pelo limiar (o limiar satura: quase tudo varia); saturação sobe no regime neon (~70%). Áudio (sem escuta): RMS mediano 0,434, silêncio 0,7%, 618 onsets — envelope denso e alto, sem afirmar sincronismo fino.

## Técnica e sistema visual

Colagem de técnicas de imagem-dado: ASCII, nuvem de pontos, fotogrametria, CGI de paisagem e neon vetorial, unidas por degradação e câmera em movimento contínuo dentro de cada regime. Informação de terceiros: vídeo de Weirdcore. Frente a D anteriores (visual music abstrata, desenho, stop-motion), aqui a matéria é o próprio dado: a imagem mostra como foi capturada/computada e colapsa nesse processo.

## Leitura

É a referência de excesso controlado do lote — e de limite. O que interessa ao motor é a arquitetura em regimes e a pausa preta no meio; o que não se transfere é o strobe. Qualquer uso dessa linguagem precisa de trava fotossensível explícita.

## Custo de reprodução no motor

Médio a alto: nuvem de pontos/fotogrametria exige captura ou simulação; ASCII e neon são baratos. A versão viável no motor é tipográfica: letra em regimes (texto → pontos → sólido → contorno luminoso) com degradação entre eles.

## Transferência sem copiar

- Style: [Mundo escaneado em colapso (M188)](../../BIBLIOTECA-DE-ESTILOS/STYLE-M188-mundo-escaneado-colapso.md)
- Technique: [Regimes de matéria digital (M188)](../../BIBLIOTECA-DE-TECNICAS/TECH-M188-regimes-de-materia-digital.md)
- Princípio: [Colapso como forma (M188)](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M188-colapso-como-forma.md)

## Veredito

Manter como referência D de regimes de matéria e colapso estrutural, com aviso fotossensível registrado. Transferir a arquitetura, nunca a intensidade de flashes.

## Registro da passagem integral

Passagem integral muted em velocidade normal via player local (`player-passagem-integral-M188.html`), display :288, porta 8288. Log: `log-reproducao-integral-M188.json` (início/fim UTC, posição final, `ended`, amostras e eventos registrados pelo player). Capturas e folhas em `~/workspace/motor-validacao/etapa-4-lote11-D/evidencias/M188/` (contato 1 fps; densas 2 fps de 0–15 s e 265–280 s), copiadas também para `~/workspace/motor-validacao/etapa-4-lote11/evidencias/M188/`.

Registro medido: início 2026-12-14T14:35:20.282Z, fim 2026-12-14T14:42:51.025Z (UTC), duração do vídeo 318.81 s, posição final 318.81 s, `ended`=true, 447 amostras, eventos ['play', 'playing', 'pause', 'ended'], capturas programadas em [8, 53, 98, 143, 188, 233, 278, 323, 368, 413, 458] s. O tempo de parede foi maior que a duração do vídeo por contenção de CPU das frentes paralelas na VM (buffering do player); a posição final e o evento `ended` confirmam a passagem integral sem salto de conteúdo.
