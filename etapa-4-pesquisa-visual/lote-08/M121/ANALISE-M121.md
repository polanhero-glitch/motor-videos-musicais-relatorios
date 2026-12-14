# M121 — "Juna" (Clairo) — @axrj2k (mograph mixed-media com UI)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — polaroids sobre papel pautado, câmera atravessando superfícies (papel → conversa → busca → CAPTCHA → cartaz de estrelas), letra digitada em interfaces e recorte ocluindo texto. Evidências: contato 1 fps, 3 densas 2 fps, capturas da passagem.

## Identificação e acesso
- Obra: fan edit mixed-media de Clairo; descrição declara "Juna / ib: @findblond" (inspired by) — faixa atribuída pela descrição/letra no quadro ("you know you make me wanna…", "buy a new dress"), sem escuta. **Editor/uploader: @axrj2k (adarsh)**; **confiança de autoria: ALTA** (conta do editor, crédito de inspiração declarado, assinatura manuscrita no fecho aos 14 s). @findblond é inspiração creditada, não coautor afirmado.
- Fonte direta: https://www.instagram.com/reel/DIOXr2MyVsv/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-13; publicado em 2026-04-09. **Status: LOCAL_COMPLETO** (15,40 s). Não redistribuído.
- Licença: nenhuma de reutilização; fotos, faixa e interfaces de marcas de terceiros protegidos. Download não é licença.
- Arquivo: 720×720 (**quadrado 1:1 cheio, não vertical** — cropdetect 720×720), 20 fps, H.264+AAC, 308 frames, 1466915 bytes, SHA-256 `4d5ec541718e6df8aa72c56dfbdb34ae805e93f1d13749794e44065cc4811c90`.
- Popularidade observada em 2026-12-13: 2.480 curtidas, 170 comentários (metadados públicos).

## Método
308 frames medidos, contato 1 fps + densas 2 fps (0–5, 5–10, 10,4–15,4 s), envelope sem escuta, passagem integral muted, inspeção pausada. Software não declarado; não afirmo ferramenta nem plugins.

## Inventário temporal (observado/medido)
- Diff mediano 13,33, p90 36,48; 31 grupos diff ≥ 10 — movimento contínuo de câmera/camadas. Áudio: RMS mediano 0,1534, sem silêncio, 19 onsets.
1. **0–2,5 s — papel de carta.** Papel pautado com notas musicais, polaroids inclinadas da artista, "Clairo" manuscrito. Gancho 1–3 s **forte**: colagem reconhecível e nome já no quadro, câmera em movimento.
2. **2,5–5 s — letra sobre vídeo.** "know you / make me wanna" em branco grande sobre imagem borrada, post de rede social emoldurado (4 s).
3. **5–8,5 s — a interface confessa.** Conversa iMessage com balões "try on / feminine" e foto entrando na conversa (5,5–6,5 s); busca digitada letra a letra "make me wanna" (7–8 s); CAPTCHA "select the images of Clairo" com grade sobre a artista (8–8,5 s).
4. **8,5–15,4 s — cartaz e fecho.** Estrelas douradas sobre creme, "BUY A NEW DRESSSSSS" gigante com câmera deslizando (8,5–10 s); página de fã com retratos e texto biográfico (10,5–11,5 s); multidão com vestido azul recortado ocluindo "THE NEW" (12–13,5 s); branco com assinatura manuscrita (14–15,4 s).

## Técnica/visual
- **Superfícies encadeadas**: papel → tela de conversa → busca → CAPTCHA → cartaz; a câmera mergulha de uma superfície na outra, sem corte seco dominante.
- **Letra digitada**: a frase aparece como ação de digitar/buscar, não como legenda — a interface encena o desejo da letra.
- **Oclusão pontual**: vestido recortado sobre texto (13 s), polaroids sobre papel com sombra.
- **Relação com o reel de Angelo**: semelhanças — fundo claro/creme, estrelas, recortes com sombra, letra como objeto, assinatura no quadro. Diferenças — aqui a letra também mora em UI real (conversa/busca/CAPTCHA), o motivo é a artista em polaroid/post, e o fecho é branco assinado contra o zoom-out do reel. Sem cópia: parentesco de linguagem mograph, soluções distintas.
- **Interpretação**: o humor nasce da interface familiar dizendo a letra; é o ingrediente que o reel não tem e que transfere bem para lyric brasileiro.

## Leitura humanizada
Sensação de diário de fã que vira celular na mão. Momento memorável: o CAPTCHA com a artista (8,5 s) — a piada visual mais completa do quarteto. Qualidade gráfica alta; branco final de ~1,4 s é cauda dispensável, registrada.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M121](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M121-a-interface-confessa.md) (ficha em staging). Style: [STYLE-M121](../../BIBLIOTECA-DE-ESTILOS/STYLE-M121-papel-de-carta-e-ui.md). Técnica: [TECH-M121](../../BIBLIOTECA-DE-TECNICAS/TECH-M121-camera-atraves-de-superficies.md). Ideia original: letra brasileira digitada e apagada numa conversa desenhada pelo motor (UI própria, sem marca real), busca que só encontra o artista recortado — sem fotos, textos ou interfaces desta obra.

## Veredito
**ANALISADA_COMPLETA**. Limitações: faixa atribuída por descrição/letra no quadro, sem escuta; software não declarado.

## Registro da passagem integral (2026-12-13 local; log em UTC)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:101), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-14T01:08:27.414Z, fim 2026-12-14T01:08:56.762Z, duração reportada 15.4 s, posição final 15.4 s, `ended=true`, 29 amostras de posição, eventos: play@0.0s, playing@0.0s, pause@15.4s, ended@15.4s. A duração de parede excedeu a do vídeo por contenção de CPU da VM (rate nominal 1, sem seek/pausa), declarado como limitação. Log bruto: `log-reproducao-integral-M121.json`; player: `player-passagem-integral-M121.html`; capturas: `evidencias/M121/capturas-passagem-integral-M121.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e densas a 2 fps.
