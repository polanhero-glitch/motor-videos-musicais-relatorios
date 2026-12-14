# Análise M214 — “Sozinho” — Peninha/Caetano Veloso, edit de @hirlalyrics (hirla’)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA (amostragem ampliada do Lote 14) · Frente brasileira M211–M215.

## Identificação e acesso
- Obra: fan edit de "Sozinho" (Peninha, famosa na voz de Caetano Veloso; áudio ao vivo de Caetano segundo metadados), trecho das perguntas "por que você me esquece e some? / e se eu me interessar por alguém? / e se ela de repente me ganha?".
- Editor: @hirlalyrics ("hirla'"), TikTok. Autoria **média-alta**: marca d'água "hirlatyrics" na base de todos os capítulos, legenda própria explicando a música, sem crédito a terceiro.
- Fonte: https://www.tiktok.com/@hirlalyrics/video/7615721965717851413 (pública, sem login; coleta 2026-12-14; publicação 2026-03-10; 1.700.000 visualizações, 361.700 curtidas e 646 comentários observados na coleta).
- Acesso: LOCAL_COMPLETO, arquivo integral da conta baixado publicamente (yt-dlp), sem contornar restrição. Licença: nenhuma declarada; download não é licença.
- Arquivo: M214.mp4, 1278×720, 30 fps, hevc+aac, 21,57 s, 647 frames decodificados, 1.617.049 bytes, SHA-256 6bff9d6f25547bd87c3545f47db2b40b0ab204a48ee7af5ce85a9c56ed509cde.
- Formato real: canvas ~16:9 com conteúdo em faixa central larga (≈2,3:1, estimativa visual) e bandas pretas — **não é vertical**.

## Método (amostragem ampliada)
Passagem integral muted em velocidade normal com log JSON; contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; 8 fps em 3 janelas de alta densidade com antes/durante/depois; 12 fps em microevento rápido; inventário computacional frame a frame separado da inspeção visual. Sem escuta de áudio: envelope é medição e sincronia fina é hipótese.

- FPS original: 30. Taxas de amostragem visual: 1, 4, 8 e 12 fps.
- Contato 1 fps: 22 quadros gerados e inspecionados (0–21.6 s).
- 4 fps (100%): 86 quadros gerados e inspecionados em 3 folhas: 4fps-M214-000-008s.jpg (0–8.0 s, 32 quadros), 4fps-M214-008-016s.jpg (8–16.0 s, 32 quadros), 4fps-M214-016-022s.jpg (16–21.6 s, 22 quadros).
- 8 fps: 96 quadros gerados e inspecionados nas janelas 3.0–7.0 s (32 quadros); 10.5–14.5 s (32 quadros); 17.0–21.0 s (32 quadros).
- 12 fps: 24 quadros gerados e inspecionados na janela 11.0–13.0 s (24 quadros).
- Total visual gerado e inspecionado: 228 quadros (contato + 4 + 8 + 12 fps), além do inventário computacional de todos os frames.
- Evidências JPG em `~/workspace/motor-validacao/etapa-4-lote14/evidencias/M214/` (contato, folhas 4 fps, janelas 8/12 fps e capturas da passagem).

## Inventário temporal (inspeção visual)
1. **0–1,2 s — preto assinado:** só a marca d'água na base.
2. **1,2–3,7 s — frase miúda alternando fundo:** "por que você me esquece" em sans pequena ao centro, fundo alternando branco/preto a cada palavra (1,25–2,5 s).
3. **3,7–4,9 s — "E some?" gigante:** script preto sobre branco em duas escalas — cópia gigante desfocada atrás, cópia nítida menor na frente (3,75–4,62 s).
4. **4,9–8,2 s — carro em P&B:** vista de janela de carro passando por casas e árvores, motion blur natural do footage; sem texto.
5. **8,2–11,2 s — segunda pergunta miúda:** preto, depois "e se eu me interessar por" em sans pequena sobre branco (9–11,12 s).
6. **11,2–13,4 s — "Alguém?" gigante:** mesmo sistema de dupla escala, agora script branco sobre preto (11,25–13,25 s).
7. **13,4–17,1 s — branco vazio:** respiro longo de tela branca só com a marca d'água.
8. **17,1–19,7 s — starburst de sol:** capim em P&B contra o sol com estrela branca translúcida ao centro; "e se ela de repente me" em sans pequena dentro da estrela (17,25–19,5 s).
9. **19,7–21,57 s — "Ganha?" gigante:** dupla escala em script branco sobre preto fechando a peça.

## Análise de movimento por evento
- **Fundo que pisca por palavra (1,25–2,5 s, 4 fps):** cada palavra nova troca o fundo branco↔preto; a frase miúda fica fixa ao centro — o ritmo é do fundo, não do texto.
- **Dupla escala com blur (3,75–4,62 s; 11,25–13,25 s; 19,75–21,25 s, 8/12 fps):** a palavra-pergunta entra pequena e desfocada, cresce com motion blur direcional e se desdobra em duas camadas — gigante cinza desfocada atrás deslizando devagar, nítida menor na frente assentada. A 12 fps (11–13 s) vê-se a camada gigante continuar deslizando para a direita depois que a nítida para: parallax tipográfico, não só escala.
- **Footage como respiro (4,9–8,2 s):** o carro em P&B carrega o movimento (parallax real de janela) enquanto a tipografia descansa.
- **Starburst translúcido (17,12–19,5 s, 8 fps):** a estrela nasce do brilho do sol (fade de opacidade sobre o flare) e a frase miúda acumula dentro dela palavra a palavra; a estrela não gira nem escala depois de nascer.

## Técnica e visual
P&B absoluto (saturação média 0,0%; RGB médio igual nos três canais) e sistema tipográfico de contraste extremo: frase miúda sans × palavra-pergunta em script gigante de dupla escala. Diff p90 16,13 e 28 grupos diff≥10 em só 21,6 s — a maior densidade de eventos do quinteto; cortes candidatos em 1,17; 9,07; 11,27; 14,7 s. Envelope (sem escuta): RMS mediano 0,039, nenhum onset pelo limiar — áudio baixo e contínuo, sem correlação fina afirmável.

## Refinamento por amostragem densa (8/12 fps)
A 4 fps, "Alguém?" parecia uma palavra só com sombra. A 12 fps (11–13 s): são duas cópias independentes — a gigante desfocada entra crescendo e continua deslizando para a direita (11,5–13 s) enquanto a nítida menor assenta e para; parallax entre camadas da mesma palavra. Também a 8 fps, o starburst do sol nasce por opacidade sobre o flare (17,12–17,38 s), não por escala.

## Leitura humanizada
Sensação: pergunta sussurrada e depois gritada em caligrafia. Gancho: a troca de fundo por palavra e o primeiro "E some?" gigante aos 3,75 s. Momento memorável: "Alguém?" em dupla escala com a cópia gigante deslizando atrás. O que a música ganha: a estrutura de perguntas da letra vira hierarquia visual — premissa miúda, pergunta enorme. Limites: respiro branco de ~3,7 s (13,4–17,1 s) sem evento; footage de carro genérico; frase miúda no limite da legibilidade.

## Transferência para o motor
- Style: [STYLE-M214-pb-script-gigante-pergunta](../../BIBLIOTECA-DE-ESTILOS/STYLE-M214-pb-script-gigante-pergunta.md) · Técnica: [TECH-M214-dupla-escala-blur-starburst-sol](../../BIBLIOTECA-DE-TECNICAS/TECH-M214-dupla-escala-blur-starburst-sol.md) · Princípio: [PRINCIPIO-M214-a-pergunta-maior-que-a-frase](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M214-a-pergunta-maior-que-a-frase.md).
- Ideia original: MPB de perguntas com premissa em sans miúda e palavra-pergunta em script de dupla escala com parallax, fundo alternando por palavra — sem copiar footage nem caligrafia desta peça.

## Veredito e limitações
ANALISADA_COMPLETA. Valor: hierarquia premissa×pergunta, dupla escala com parallax, fundo rítmico. Limitações: sem escuta; autoria média-alta; respiro branco longo registrado.

## Registro da passagem integral
Chrome sobre Xvfb, vídeo local muted, `playbackRate=1`, sem seek. Início 2026-12-14T16:51:11.516Z, fim 2026-12-14T16:51:33.336Z; duração 21.57 s; posição final 21.57 s; `ended=true`; 21 amostras de 1 s; eventos: play@0.0s, waiting@0.0s, playing@0.0s, pause@21.6s, ended@21.6s. Capturas x11grab aos 2.6, 8.2, 13.4, 18.5 s em `capturas-passagem-integral-M214.jpg` (evidências). Player: `player-passagem-integral-M214.html`; log: `log-reproducao-integral-M214.json`.
