# M189 — Moderat, “Bad Kingdom” (2013), dir./ilustração Pfadfinderei

Status: ANALISADA_COMPLETA (fonte oficial integral, passagem integral muted, contato 1 fps + 2 densas inspecionados). Território: D (motion design/visualizers/visual music/experimental). Nível de análise: profunda — sistema editorial de linha única com rolagem contínua; referência de narrativa desenhada transferível a lyric video. Pesquisa da Etapa 4 do motor de vídeos musicais — teste/validação de capacidade e absorção de referência, não edit para postar nem produto final.

## Identificação e acesso

- Obra: Moderat, “Bad Kingdom” (2013), dir./ilustração Pfadfinderei.
- Fonte: https://www.youtube.com/watch?v=3NPxqXMZq7o — “Moderat - Bad Kingdom”, canal Monkeytown Records (gravadora), upload em 2013-07-01.
- Consulta/download: 2026-12-14. Popularidade observada na fonte nessa data: 25.543.642 visualizações (metadados do download; número daquela consulta, não promessa atual).
- Cópia local de análise: 32.864.361 bytes, H.264/AAC, 854×480, 30 fps, duração 265,59 s. Status: LOCAL_COMPLETO.
- SHA-256 da cópia: `c4d25c09514e836abf2e0b4e180fe400e0014f3a5a91b8218fa6cda757d94dd0`.
- Licença: nenhuma licença livre declarada localizada nos metadados do upload (campo de licença vazio). Download para análise interna não é licença nem autorização de reuso.

## Método

Pipeline da Etapa 4 (`pipeline.py`, `contato.py`, `passagem_integral.py` em `~/workspace/motor-validacao/etapa-4-lote11-D/`): inventário computacional de todos os frames (diff, luma, saturação), folha de contato a 1 fps e duas folhas densas a 2 fps inspecionadas visualmente, envelope de áudio medido sem escuta e passagem integral muted em velocidade normal com log JSON e capturas. Inventário computacional ≠ inspeção humana de cada frame: a cobertura integral é por medição; a inspeção visual é amostral densa. Sem escuta, não se afirma sincronismo fino entre imagem e som. Observação das folhas é separada de informação de terceiros, sempre marcada. Download público com yt-dlp até 720p só para análise interna, sem redistribuição; download não é licença. Na VM foi necessário `--no-check-certificates` por falha de cadeia TLS do proxy local — sem login, cookies, DRM, paywall ou contorno de bot-check.

## Inventário temporal (observado nas folhas + medido)

- ~0–20 s: paisagem, escritório, multidão, mão desenhando, rua e container — o mundo em tinta azul se apresenta rolando.
- ~20–60 s: gráfico, carros, leão, mapa/rede, olho atrás de óculos, savana e cidade se alternando na rolagem.
- Densa 60–75 s: multidão em fila diante de prédio, zebra na mira de rifle, homem com animal morto, placa “WHITE AREA / BLANKE GEBIED”, ônibus com soldados.
- ~75–132 s: festa, dados, carro esportivo, rua, zebra em close, televisão, família — motivos de status e mídia.
- ~132–175 s: jornal com manchete, reunião, retrato, touro, carro, cidade — poder e negócio.
- ~175–195 s: rua, palácio, mapa, olho gigante, explosão se formando.
- Densa 195–210 s: explosão desenhada em raios, rua em perspectiva com homem de sobretudo, cães atacando, interrogatório, estrangulamento, faca atrás das grades.
- ~210–262 s: biblioteca, telefone, gráfico em queda, casamento, rua — restos da história rolando.
- ~262–266 s: logos sobre preto.
- Medição: diff mediano 11,8, p90 44,67; luma alta (fundo branco) com vinheta; saturação baixa a média (tinta azul). Áudio (sem escuta): RMS mediano 0,350, silêncio 2,6%, 205 onsets. Limitação declarada: a melhor variante H.264 até 720p obtida foi 480p; não se infla a resolução.

## Técnica e sistema visual

Ilustração em linha única (azul-marinho) animada por rolagem, zoom e parallax, com hachura e vinheta. O desenho é editorial e narrativo ao mesmo tempo: cada quadro poderia ser uma gravura de jornal. Frente a D anteriores de desenho, o diferencial é a continuidade da rolagem e o texto dentro do mundo desenhado, não sobre ele.

## Leitura

É a referência mais diretamente útil para lyric video narrativo: uma faixa desenhada que rola, motivos que voltam e letra que pode morar em placas e manchetes. A paleta de uma tinta só também é uma trava de estilo forte e barata de manter.

## Custo de reprodução no motor

Médio: o custo é desenho consistente em faixa longa e direção da rolagem; a renderização em si é simples. No motor, panorama vetorial com parallax e motivos reutilizáveis com variação é viável.

## Transferência sem copiar

- Style: [Tinta azul editorial sobre branco (M189)](../../BIBLIOTECA-DE-ESTILOS/STYLE-M189-tinta-azul-editorial.md)
- Technique: [Rolagem lateral com motivos recorrentes (M189)](../../BIBLIOTECA-DE-TECNICAS/TECH-M189-rolagem-lateral-motivos.md)
- Princípio: [O poder marcha e apodrece (M189)](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M189-poder-marcha-e-apodrece.md)

## Veredito

Manter como referência D de narrativa em linha única e rolagem contínua. Transferir tinta única, motivos recorrentes e texto diegético; não copiar ilustrações.

## Registro da passagem integral

Passagem integral muted em velocidade normal via player local (`player-passagem-integral-M189.html`), display :289, porta 8289. Log: `log-reproducao-integral-M189.json` (início/fim UTC, posição final, `ended`, amostras e eventos registrados pelo player). Capturas e folhas em `~/workspace/motor-validacao/etapa-4-lote11-D/evidencias/M189/` (contato 1 fps; densas 2 fps de 60–75 s e 195–210 s), copiadas também para `~/workspace/motor-validacao/etapa-4-lote11/evidencias/M189/`.

Registro medido: início 2026-12-14T14:35:20.415Z, fim 2026-12-14T14:42:04.884Z (UTC), duração do vídeo 265.59 s, posição final 265.59 s, `ended`=true, 401 amostras, eventos ['play', 'playing', 'pause', 'ended'], capturas programadas em [8, 53, 98, 143, 188, 233, 278, 323, 368, 413] s. O tempo de parede foi maior que a duração do vídeo por contenção de CPU das frentes paralelas na VM (buffering do player); a posição final e o evento `ended` confirmam a passagem integral sem salto de conteúdo.
