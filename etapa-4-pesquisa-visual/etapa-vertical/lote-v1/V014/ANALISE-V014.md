# V014 — Wuthering Waves — @noxuire_ (edit de game vertical, 9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — edit de personagens de jogo gacha (17,6 s, 60 fps): desfile de presenças em retrato, cada personagem entra por um detalhe (salto, perfil, olhar) e sai no corte. Sem duplicar obra/editor do corpus M001–M250/extras (grep nos títulos em 2026-12-14, sem ocorrência de Wuthering Waves/Noxuire).

## Identificação e acesso
- Obra: fan edit de *Wuthering Waves* (Kuro Games), três personagens. **Editor/uploader: @noxuire_ (Noxuire)** — legenda em primeira pessoa sobre a intenção do edit ("This edit captures that exact vibe…") e assinatura "NOXUIRE" integrada à cena (placa na água, 7,5–9,0 s) — **confiança de autoria: ALTA para a edição**; clipes do jogo sem licença.
- Fonte direta: https://www.instagram.com/reel/DWGycarmvzm/ — cópia local baixada sem login (yt-dlp público) em 2026-12-14; publicado em **2026-03-20** (upload_date 20260320, ano conferido). **Status: LOCAL_COMPLETO** (17,633 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920 (**9:16**), **60 fps**, VP9, 1058 frames, 6.998.456 bytes, SHA-256 `270ace24b48bb874b541b7b986a19be0b6ebcd71c2dd6a65e559ec8d71dc0ca6`.
- **Vertical FORTE (medição):** cropdetect 1080:1920:0:0 em 16/16 amostras 1 fps (o script de área ativa falhou num quadro preto do fecho; a medição por cropdetect + inspeção das folhas cobre o arquivo). Personagens em pé/perfil ocupando a altura: pernas e salto descendo a coluna (0–2,3 s), corpo inteiro entre arcos com pombos (9,25–10,75 s), retrato de meio corpo (12,68–13,75 s). Só o fecho (15,25–17,63 s) é preto com o logo do jogo — cartela, não faixa. Sem letterbox, sem rotação.
- Popularidade observada em 2026-12-14 (metadados baixados): **70.703 curtidas, 503 comentários**; visualizações não expostas — o maior alcance da frente, registrado sem confundir com qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas: contato 1 fps (18), **4 fps 100%** (71), **8 fps em 3 janelas** (1,8–3,2; 6,5–8,0; 11,8–13,2 s — 34) e **12 fps** (5,5–6,8 s, 16; justificativa: a troca de personagem pelo cabelo/perfil em ~5,83 s). **Total gerado e inspecionado: 141 thumbs** (+ 2 crops). Inventário computacional dos 1058 frames é medição separada. Sem escuta de áudio.

## Inventário temporal (observado/medido)
- Diff mediano 1,74, p90 9,03; 6 cortes candidatos (2,37; 3,98; 7,23; 12,45; 14,03; 15,3 s). Áudio: RMS mediano 0,119, silêncio 0,0%, 11 onsets (medição, sem escuta).
1. **0–3,98 s — entrada pelo salto.** Pernas e salto alto descendo em câmera lenta sobre piso espelhado (0–2,3 s, 8 fps: o pé descalço toca o chão em 2,17 s), corte para o perfil de cabelo vermelho olhando para cima, taça dourada ao fundo (2,42–3,75 s). Gancho por detalhe, rosto só depois.
2. **3,98–7,23 s — olhar frontal e perfil rosa.** Personagem de cabelo rosa claro encara a câmera com ornamentos dourados e brilho quente (4,0–5,83 s); o corte acontece dentro do cabelo e ela já está de perfil contra o céu (5,92–7,12 s, 12 fps) — troca de cena escondida na massa de cabelo.
3. **7,23–12,45 s — loira na água e entre arcos.** Sentada à beira d'água com a placa "NOXUIRE" (7,25–9,0 s), depois em pé entre arcos brancos com pombos atravessando o quadro (9,25–10,75 s), close da boca com picolé roxo gigante em primeiro plano (11,0–12,3 s).
4. **12,45–15,3 s — uniforme cinza.** Corte para a personagem de cabelo azulado em uniforme, meio corpo ocupando a coluna, mão na gravata vermelha (12,68–13,75 s; crop de 13,0 s mostra textura do tecido e do cinto), perfil final com brinco de cristal (14,0–15,0 s).
5. **15,3–17,63 s — cartela.** Preto com o logo "WUTHERING WAVES" pequeno no centro (16–17 s). Fecho de marca, 2,3 s de tela quase vazia.

## Análise de movimento por evento
- **Antes/durante/depois da troca pelo cabelo (5,5–6,8 s, 12 fps):** antes, olhar frontal estável (5,5–5,83 s); durante, um único quadro de cabelo rosa enchendo a tela (5,92 s); depois, perfil já em outra luz/cenário (6,0–6,75 s). É corte seco disfarçado por massa de cor semelhante — não é morph demonstrável nas folhas.
- **Pombos e picolé como primeiro plano:** elementos grandes e desfocados cruzam a frente da personagem (10,0–10,75 s; 11,0–12,3 s) criando profundidade em z-order dentro do clipe do jogo; a assinatura na placa (7,5–9,0 s) está em screen-space inclinado, sem aderência ao cenário — não é tracking.
- **Tracking:** nenhum overlay adere a ponto móvel; profundidade vem do próprio footage.

## Técnica/visual
- Clipes promocionais do jogo reenquadrados em retrato, câmera lenta, cor luminosa e pele brilhante; cortes por olhar/detalhe; assinatura integrada como objeto de cena.
- Vertical como vitrine: cada personagem é apresentada em pé na coluna, do salto ao olhar — o formato de "desfile" que o gacha já sugere.

## Leitura humanizada
Sensação de vitrine de luxo: tudo brilha, ninguém faz nada além de existir bonito. Momento memorável: o pé descalço tocando o piso espelhado (2,17 s) e os pombos cruzando os arcos (10,25 s). Defeitos: 2,3 s finais de cartela preta desperdiçam o fecho; a sexualização dos enquadramentos (pernas, picolé) é o conteúdo, não um recurso; sem tipografia, o edit depende só do footage oficial.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V014-desfile-de-presencas](../../principios/PRINCIPIO-V014-desfile-de-presencas.md). Style: [STYLE-V014-gacha-luminoso](../../estilos/STYLE-V014-gacha-luminoso.md). Técnica: [TECH-V014-corte-por-olhar](../../tecnicas/TECH-V014-corte-por-olhar.md). Ideia original: lyric vertical como desfile — figuras desenhadas pelo motor entram por um detalhe (mão, tecido, olhar), ocupam a coluna por 3–4 s e saem no corte escondido numa massa de cor — sem personagens, clipes ou logo deste jogo.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional de game). **Vertical 9:16: FORTE** (cropdetect integral; cartela final declarada). Limitações: sem escuta; área ativa medida por cropdetect após falha do script num quadro preto.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted — log (ended=true, posição final 17,633 s, 21 amostras); player `player-passagem-integral-V014.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V014/`. Inspeção: contato 18 + 4 fps 71 + 8 fps 34 + 12 fps 16 = 141 thumbs.
