# M094 — Katy Perry, "Roar" (Lyric Video) — letra como conversa de chat decifrada em emoji

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — tipografia integrada a interface, com substituição de palavras por emoji, rolagem, remetentes como vozes e relógio narrativo; exige leitura de sistema, não só de hierarquia.

## Identificação e acesso
- Obra: lyric video de "Roar" (Katy Perry) em que a letra chega como conversa de grupo em interface de mensagens, com palavras substituídas por emoji. O item do archive.org não declara criador nem data da obra (título "Katy Perry Roar ( Lyric Video)", descrição apenas "Music", adicionado em 2016-07-11 por uploader terceiro) — **oficial pela forma/conteúdo observados** (produção de estúdio, abertura filmada, interface desenhada para a faixa), mas a oficialidade **não é declarada nos metadados**; confiança registrada como média-alta por observação, não por declaração. Editor ≠ uploader.
- Fonte direta: https://archive.org/details/KatyPerryRoarLyricVideo — arquivo "Katy Perry - Roar (Lyric Video).mp4" baixado do download oferecido pelo archive.org em 2026-12-13 (19.450.292 bytes). O item contém outros arquivos de Eurovision, não analisados.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 236,2 s). Data de consulta: 2026-12-13.
- Licença/origem: nenhuma `licenseurl` declarada — tratado como obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 640×360, 23,976 fps, H.264+AAC, 5.664 frames decodificados, SHA-256 `cc52fd799b7f93c08a7189168b0a35053a5e14aae01dcedec16f862d5a7b67c9`. Cópia em baixa resolução; conclusões de sistema valem para ela, detalhes finos de emoji são limitados pela resolução.
- Popularidade: **não verificável** a partir do item; nenhum número é alegado.

## Método
Pipeline do lote: todos os **5.664 frames** decodificados e medidos, contato 1 fps + 2 densas a 2 fps (0–15 s, abertura POV e mergulho na tela; 175–190 s, enxurrada de emoji do refrão), envelope/onsets medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção sobre as folhas. Observação separada de hipótese; sincronismo fino mensagem×voz não é alegado (sem escuta).

## Inventário temporal (observado/medido)
- Diff mediano 1,67/255, p90 12,23, máximo 174,06 (mergulhos e interlúdios filmados). **13 cortes candidatos** pelo limiar do pipeline (35,71; t = 6,97, 9,84, 12,26, 78,70, 145,23, 151,03, 155,20, 163,12, 174,42, 209,21, 211,00, 224,35, 229,02 s); 144 grupos de mudança a diff ≥ 10 (57 a ≥ 18) — a rolagem do chat gera mudança constante sem corte. Luma médio 183,8 (interface clara), saturação média 22,2%, subindo nos refrões coloridos (blocos 60–80 s: 29–36%; 175–195 s: 27–41%).
- Áudio medido: RMS mediano 0,1399, p95 0,2193, máximo 0,2658, silêncio 3,0%, 49 onsets pelo critério de salto (hipótese; sem escuta).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–12,3 s — POV que mergulha na tela (densa).** Preto, teto desfocado, mão que alcança a mesa, pega o celular e digita (7–11,5 s); a câmera entra na tela e a interface ocupa o quadro (12,3 s). O lyric se apresenta como objeto cotidiano antes de ser texto.
2. **12,3–55 s — a conversa começa.** Grupo "MOM'S HOME" com participantes nomeados (Katy, Shanny, Ferras, Mamma Mia, Johnny Wu, Sluzanne, "SKEET" — nomes legíveis no cabeçalho); a primeira mensagem é digitada no campo inferior e enviada (12,5–14,5 s: "I used [emoji] my [emoji] and my [emoji]"); versos alternam remetentes, cada um com nome/cor, palavras-chave trocadas por emoji e conectivos em texto. Carimbo de hora: 8:45 AM.
3. **55–90 s — refrão colore o fundo.** O fundo rabiscado branco ganha amarelo/laranja (60–80 s), as mensagens encurtam e repetem; interlúdio filmado de mão/carta por volta de 78,7–85 s quebra a interface e devolve o corpo.
4. **90–145 s — versos em interface clara.** Retorno ao fundo branco, hora avançando (9:19 AM → 10:05 AM nas folhas), mesma gramática de remetentes; a leitura já está treinada e a decifração acelera.
5. **145–175 s — ponte agitada.** Blocos 145–175 s têm os maiores diffs medianos da interface (2,0–9,8) e luma caindo (105–166): fundo mais saturado, mensagens maiores/rápidas, cortes candidatos em 145,23, 151,03, 155,20, 163,12, 174,42 s.
6. **175–210 s — enxurrada de emoji (densa).** O refrão vira grade: balões só com sinos e explosões repetidos em fileiras (176–186 s), fundo amarelo→laranja saturado, hora 2:16 PM; depois a frase volta a se montar com emoji pontuais ("I got the [olho] of the [tigre]…", 182,5 s em diante).
7. **210–236 s — fecho.** Últimos refrões em fundo colorido, corte para gato filmado (~229 s) e preto final (bloco 235 s: luma 15,3).

## Técnica/visual
- **Gancho 1–3 s (observado)**: quase nenhum — preto e teto desfocado. O gancho real é aos 12 s, quando a tela vira o mundo e a primeira frase precisa ser decifrada. Anti-gancho de abertura compensado por sistema.
- **Tipografia integrada**: a letra mora numa interface com regras próprias — remetente, balão, campo de digitação, botão Send, carimbo de hora. A substituição por emoji é parcial e inteligente: pictografa substantivos/verbos concretos e mantém a sintaxe em texto, então a frase continua legível como jogo. O refrão dispensa sintaxe e vira textura de emoji repetidos.
- **Transições motivadas**: mergulho no objeto (celular), rolagem da conversa, mudança de cor do fundo como capítulo, interlúdios filmados como respiro corporal. A hora que avança (8:45 AM → 2:16 PM) estrutura o tempo sem cartela.
- **Vertical/celular**: obra horizontal de interface de celular — paradoxo produtivo: em tela vertical o chat ganharia escala; aqui o texto é miúdo e exige tela cheia. Para o motor, a lição é desenhar a interface já no formato de destino.
- **Interpretação**: o lyric vira conversa entre amigos contando a música um para o outro; quem assiste entra no grupo e decifra junto — participação sem interatividade real.

## Leitura humanizada
Sensação: estar no grupo de mensagens da família vendo a música ser contada. Gancho: decifrar a primeira frase. Momento memorável: a grade de sinos/explosões (176–186 s), quando a letra desiste de ser frase e vira coro visual. O que a música ganha: vozes — cada verso tem remetente, e o refrão é todo mundo falando ao mesmo tempo. Espontâneo/artesanal/autoral: autoral de estúdio com humor de interface; o desenho do fundo rabiscado e os nomes dos participantes dão assinatura. Qualidade × popularidade: sistema muito bem resolvido; popularidade não verificável pelo item e não inferida. Por que merece espaço entre 200: é o exemplo mais completo do corpus de tipografia integrada a interface com leitura por decifração — distinto de balão de HQ (M059) e de mundo etiquetado (M037).

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M094](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M094-ler-decifrando.md). Style: [STYLE-M094](../../BIBLIOTECA-DE-ESTILOS/STYLE-M094-chat-emoji-que-decifra.md). Técnica: [TECH-M094](../../BIBLIOTECA-DE-TECNICAS/TECH-M094-substituicao-emoji-rolagem-chat.md). Ideia original derivada: lyric de MPB/funk melódico como conversa de grupo desenhada pelo motor, substantivos virando pictogramas próprios, remetentes como vozes, hora avançando e fundo mudando de cor no refrão — sem usar interface, nomes, emoji ou letra da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: oficialidade e data não declaradas nos metadados do item (confiança por observação registrada); cópia 640×360 limita detalhe fino; sem escuta (muted).

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:93), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T21:13:59.637Z, fim 2026-12-13T21:17:56.665Z, duração reportada 236.239819 s, posição final 236.239819 s, `ended=true`, 236 amostras de posição (salto máximo 1.001 s, 0 pausadas), eventos: play@0.0s, playing@0.0s, pause@236.2s, ended@236.2s. Log bruto: `log-reproducao-integral-M094.json`; player: `player-passagem-integral-M094.html`; capturas da janela durante a reprodução: `evidencias/M094/capturas-passagem-integral-M094.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e as duas densas.
