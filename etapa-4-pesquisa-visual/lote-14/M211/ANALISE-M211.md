# Análise M211 — “Moça” — Jorge Ben Jor, edit de @san.editz76 (San)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA (amostragem ampliada do Lote 14) · Frente brasileira M211–M215.

## Identificação e acesso
- Obra: fan edit de "Moça" (Jorge Ben Jor), trecho "ah se eu pudesse fazer flores e estrelas / o mundo seria mais belo / o homem seria respeitado pelo homem / eu conquistaria você, moça".
- Editor: @san.editz76 ("San"), Instagram. Autoria **alta**: legenda declara "Primeira edição de tipografia (da trabalho dms)" e credita a ideia a @claricerodrigues___ ("IB: dona da ideia") — execução própria declarada, conceito inspirado; assinatura "SAN" discreta em todos os capítulos.
- Fonte: https://www.instagram.com/reel/DazXdNOiepk/ (pública, sem login; coleta 2026-12-14; publicação 2026-07-15; 12 curtidas e 7 comentários observados na coleta).
- Acesso: LOCAL_COMPLETO, arquivo integral do editor baixado publicamente (yt-dlp), sem contornar restrição. Licença: nenhuma declarada; download não é licença.
- Arquivo: M211.mp4, 360×640, 30 fps, h264+aac, 45,30 s, 1.359 frames decodificados, 1.703.474 bytes, SHA-256 6c87da38ce9a1e428dc2771391829356b7d79902b24cc5c91b846d582e8cbe7e.
- Formato real: canvas 9:16, mas o conteúdo é faixa ~328×408 (≈4:5) centrada com bandas pretas acima/abaixo (cropdetect 328:408:16:116; confirmado visualmente a 4 fps) — **não é 9:16 nativo de conteúdo**.

## Método (amostragem ampliada)
Passagem integral muted em velocidade normal com log JSON; contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; 8 fps em 3 janelas de alta densidade com antes/durante/depois; 12 fps em microevento rápido; inventário computacional frame a frame separado da inspeção visual. Sem escuta de áudio: envelope é medição e sincronia fina é hipótese.

- FPS original: 30. Taxas de amostragem visual: 1, 4, 8 e 12 fps.
- Contato 1 fps: 45 quadros gerados e inspecionados (0–45.3 s).
- 4 fps (100%): 181 quadros gerados e inspecionados em 6 folhas: 4fps-M211-000-008s.jpg (0–8.0 s, 32 quadros), 4fps-M211-008-016s.jpg (8–16.0 s, 32 quadros), 4fps-M211-016-024s.jpg (16–24.0 s, 32 quadros), 4fps-M211-024-032s.jpg (24–32.0 s, 32 quadros), 4fps-M211-032-040s.jpg (32–40.0 s, 32 quadros), 4fps-M211-040-046s.jpg (40–45.3 s, 21 quadros).
- 8 fps: 96 quadros gerados e inspecionados nas janelas 2.5–6.5 s (32 quadros); 15.0–19.0 s (32 quadros); 30.5–34.5 s (32 quadros).
- 12 fps: 24 quadros gerados e inspecionados na janela 15.7–17.7 s (24 quadros).
- Total visual gerado e inspecionado: 346 quadros (contato + 4 + 8 + 12 fps), além do inventário computacional de todos os frames.
- Evidências JPG em `~/workspace/motor-validacao/etapa-4-lote14/evidencias/M211/` (contato, folhas 4 fps, janelas 8/12 fps e capturas da passagem).

## Inventário temporal (inspeção visual)
1. **0–2,9 s — preto assinado:** tela preta, só a assinatura "SAN" esmaecida; respiro longo antes do primeiro capítulo.
2. **2,9–12,7 s — retrato recortado:** foto vintage de Jorge Ben ao microfone, recorte com contorno branco grosso sobre fundo quente; fade-in lento com vinheta (2,9–4,7 s); typewriter miúdo em fonte de máquina de escrever acumula "ai se eu pudesse" (4,75–6,1 s) e depois, no topo, "fazer flores e estrelas" (9,25–10,75 s).
3. **12,7–15,9 s — oceano pintado:** corte para mar dourado de pintura; "o mundo seria mais belo" datilografado sobre a linha do horizonte (13,5–15,25 s).
4. **15,9–22,2 s — palco recortado:** banho vermelho progressivo (15,87–16,28 s) revela Jorge Ben de terno vermelho com violão, recorte de contorno branco sobre cortina dourada; "o homem seria respeitado pelo homem" acumula embaixo à esquerda (16,5–20,5 s).
5. **22,2–31,3 s — mãos da Criação:** wipe/fade para fundo amarelo granulado com as duas mãos (referência à Criação de Adão) e faísca entre os dedos; "ah se eu pudesse" entra deslizando do canto (23,25–24,5 s), some (25,75 s) e "fazer flores e estrelas" volta inclinado embaixo (27,5–29 s).
6. **31,3–36,4 s — flores pintadas:** moldura de tira de filme (31,38 s) e blur horizontal de transição (31,5–32 s) abrem para pintura de flores amarelas/laranja; "eu conquistaria você" datilografado ao centro (32,62–35,25 s).
7. **36,4–45,3 s — silhueta e título:** fade para fundo escuro; a palavra "moça" em recorte de papel surge sozinha (37,75 s), apaga (39,5 s) e volta sobre a silhueta feminina de costas contra fundo amarelo (40,25–44,75 s), com fade final.

## Análise de movimento por evento
- **Fade com vinheta (2,9–4,7 s, 8 fps):** o retrato nasce do preto por opacidade + abertura de vinheta elíptica, sem deslocamento; easing suave, ~1,8 s. Camadas: fundo quente / recorte com contorno / assinatura. Legibilidade: a letra só entra depois que a imagem assenta.
- **Typewriter palavra a palavra (4,75–6,1 s; 9,25–10,75 s; 13,5–15,25 s; 32,62–35,25 s):** cada palavra aparece por fade curto (~0,12 s a 8 fps) na posição final, sem deslize; a frase acumula e permanece. Hipótese: reveal por máscara de opacidade por palavra (confiança alta; sincronia fina com a voz é hipótese sem escuta).
- **Banho de cor entre capítulos (15,87–16,7 s, 12 fps):** o oceano dourado satura para vermelho (15,87–16,12 s), a silhueta do palco surge ainda vermelha (16,28 s), o contorno branco do recorte nasce (16,37 s) e a cor normaliza até ~16,7 s. Não há corte seco: é transição por gradação de cor sobre troca de capítulo (ver refinamento).
- **Entrada inclinada da frase (23,25–24,5 s; 27,5–29 s):** "ah" entra da borda esquerda já inclinado e a frase se completa na diagonal, ecoando a diagonal das mãos; direção esquerda→centro, sem overshoot visível a 4 fps.
- **Tira de filme + blur (31,38–32 s, 8 fps):** moldura com perfurações enquadra as mãos por ~0,25 s e um blur horizontal varre o quadro antes das flores — transição de "projetor" entre capítulos.
- **Título sobre silhueta (40,25–41,75 s):** a silhueta clareia por fade enquanto "moça" já está fixa ao centro; o texto não acompanha o corpo (sem tracking), a revelação é do fundo.

## Técnica e visual
Colagem em capítulos: cada verso ganha um mundo (retrato, oceano, palco, mãos, flores, silhueta) unificado por paleta quente (luma médio 52,8; RGB médio 75/56/27; saturação média 34,3%), grão e contorno branco de recorte. A tipografia é deliberadamente miúda — fonte de máquina de escrever com fundo de papel recortado — e funciona como legenda datilografada dentro da colagem, não como protagonista. Inventário: diff mediano 0,38, p90 1,55, 1.011/1.359 frames quase parados; só 3 cortes candidatos do limiar (16,27; 22,6; 31,63 s) e 7 grupos diff≥10 — a peça é quase estática, o movimento mora nas transições e no typewriter. Envelope de áudio (medição sem escuta): RMS mediano 0,125, 22 onsets, silêncio 1,8%.

## Refinamento por amostragem densa (8/12 fps)
A 1–4 fps, a passagem oceano→palco (15,75–16,25 s) parecia corte seco com flash vermelho. A 12 fps (15,7–17,7 s) ela se revela transição contínua: saturação vermelha progressiva do oceano (15,87–16,12 s), silhueta do palco ainda banhada de vermelho (16,28 s), nascimento do contorno branco do recorte (16,37 s) e normalização da cor até ~16,7 s. Interpretação refinada: banho de cor como ponte entre capítulos, não corte.

## Leitura humanizada
Sensação: álbum de recortes quente e artesanal; o gancho é tardio (2,9 s de preto) e a recompensa é a sequência de mundos dourados. Momento memorável: as mãos da Criação com a frase inclinada acompanhando a diagonal (23–31 s) e o título "moça" colado nas costas da silhueta. O que a música ganha: o desejo condicional ("ah se eu pudesse") vira colagem de cartões-postais impossíveis. Espontâneo/artesanal/autoral: alto — primeira edição declarada, contorno de tesoura, letra miúda de máquina de escrever. Limite: letra pequena demais para leitura em tela de celular sem zoom; capítulos parados por 6–9 s.

## Transferência para o motor
- Style: [STYLE-M211-colagem-quente-recorte-branco](../../BIBLIOTECA-DE-ESTILOS/STYLE-M211-colagem-quente-recorte-branco.md) · Técnica: [TECH-M211-capitulos-colagem-typewriter](../../BIBLIOTECA-DE-TECNICAS/TECH-M211-capitulos-colagem-typewriter.md) · Princípio: [PRINCIPIO-M211-a-letra-datilo-na-colagem](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M211-a-letra-datilo-na-colagem.md).
- Ideia original (sem copiar imagens nem ordem): edit MPB em capítulos de colagem desenhada pelo motor, um mundo por verso, recorte com contorno claro e letra datilografada acumulando — com a letra maior que aqui para não perder legibilidade.

## Veredito e limitações
ANALISADA_COMPLETA. Valor para o motor: gramática de capítulos-colagem com contorno de recorte e typewriter miúdo; transição por banho de cor. Limitações: sem escuta (sincronia fina é hipótese); fonte 360×640 limita leitura de detalhe; autoria do conceito creditada a terceira pessoa pela própria editora.

## Registro da passagem integral
Chrome sobre Xvfb, vídeo local muted, `playbackRate=1`, sem seek. Início 2026-12-14T16:48:09.091Z, fim 2026-12-14T16:48:55.106Z; duração 45.30 s; posição final 45.30 s; `ended=true`; 45 amostras de 1 s; eventos: play@0.0s, playing@0.0s, pause@45.3s, ended@45.3s. Capturas x11grab aos 5.4, 17.2, 28.1, 39.0 s em `capturas-passagem-integral-M211.jpg` (evidências). Player: `player-passagem-integral-M211.html`; log: `log-reproducao-integral-M211.json`.
