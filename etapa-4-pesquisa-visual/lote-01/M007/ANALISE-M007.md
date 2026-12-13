# M007 — *Get Creative!* (2002), Creative Commons / Ryan Junell

**Status: ANALISADA_COMPLETA** (critérios do protocolo/aditivo §9).

## Identificação e acesso
- Obra: *Get Creative!*, filme animado em Flash da Creative Commons (roteiro de Glenn Otis Brown; direção e animação de Ryan Junell), 2002. Tipografia cinética + pictogramas + colagem de jornal/foto, narrado (não é clipe musical; entra pelo território tipografia/colagem).
- **Ligação brasileira**: a página oficial oferece a versão em português traduzida pela equipe do iCommons Brazil (Ronaldo Lemos, Carlos Affonso de Souza e Bruno Magrani, apresentada em Porto Alegre em 2004). A página da versão PT retornou 403 na consulta de 2026-12-13 e não foi contornada; a análise usa a versão original em inglês do download oficial.
- Fonte: download oficial Creative Commons. Página: https://mirrors.creativecommons.org/getcreative/ · arquivo baixado: http://mirrors.creativecommons.org/movingimages/webm/GetCreative_360p.webm (listado na página oficial https://creativecommons.org/videos/get-creative)
- Data de consulta/download: 2026-12-13. **Status de acesso: LOCAL_COMPLETO**.
- Licença: **CC BY-NC-SA 1.0** (página do filme linka a licença; créditos finais no próprio vídeo, 376–396 s). Evidências só contato sheets reduzidas, com atribuição nesta ficha.
- Arquivo analisado: WebM VP8 480×360, 12 fps (taxa do Flash original), 397,17 s (6:37), 4.766 frames + Vorbis; 13.717.291 bytes; SHA-256 `02c739d6970e9db1f68e8985041e393e66f2636d19375244dad43eaff969862e`.

## Método (piloto M001 reaplicado)
Inventário integral dos 4.766 frames (`inventario-M007-frames.csv`), contato sheets 1 fps (4 folhas) + 4 densas em `../evidencias/M007/`. Áudio só medido (`audio-medicao-M007.json`: RMS 0,1017, 277 onsets — narração + música de fundo), **sem escuta alegada**; o conteúdo verbal é lido do texto em tela.
- **Passagem integral**: 2026-12-13, Chrome for Testing 158.0.8127.107 sobre Xvfb (display virtual), página local mínima com `<video>` muted, `playbackRate=1.0`, sem seek: início 2026-12-13T15:06:47.215Z UTC, fim 2026-12-13T15:13:25.238Z UTC; duração reportada 397.17 s, posição final 397.17 s, `ended=true`; eventos apenas play/playing no início e pause/ended no fim (nenhum seeking/seeked/waiting/stalled); 397 amostras a cada 1 s, nenhuma pausada, rate 1 em todas; tempo de relógio play→ended 397.9 s. Áudio muted, sem escuta alegada. Log bruto: `log-reproducao-integral-M007.json`; captura de verificação durante a reprodução em `../evidencias/M007/captura-passagem-seq-35s.jpg`. Tentativa anterior em paralelo (3 players) foi descartada por esticar o relógio por contenção de CPU e refeita sequencialmente; log da tentativa guardado como `log-tentativa-paralela-M007.json`.
- **Segunda passagem**: contato sheets integrais + densas abaixo.

## Inventário temporal (observado/medido)
Diff mediano **1,19/255** (o menor do trio), 2.205/4.766 frames quase parados (46% — holds de leitura), p90 20,33, máximo 94,16; só 10 picos acima do limiar de corte (diff ≥ 62,25): a linguagem é de **transição contínua**, não de corte. Luma média 217,2 (fundo branco), saturação média 7,4% (paleta enxuta: vermelho, azul-claro, preto, amarelo).
Blocos:
- 0–10 s: logo CC, título "GET CREATIVE" em faixa de jornal.
- 10–40 s: caso White Stripes — pictogramas vermelhos com guitarra em zoom/pan contínuo (12–15 s: a guitarra enche a tela), foto da banda emoldurada (36–39 s).
- 40–70 s: upload, página do *New York Times* em colagem ("AN UNINVITED BASSIST TAKES TO THE INTERNET", 43–59 s), zoom no texto do jornal com marca-texto amarelo na frase-chave (59–61 s), balões "OK?" / "YEAH!" (62–64 s), aperto de mão gigante (65–66 s).
- 70–99 s: pictograma azul, computador com leque de setas (82–85 s) e a **frase que atravessa a tela** "it can be that easy when you skip the intermediaries" em duas escalas deslizando (85–89 s, densa); semáforo como metáfora (96–99 s).
- 99–139 s: globo terrestre em colagem fotográfica, ícones orbitando (116–119 s), personagem "©" vermelho, grade de obras protegidas que se preenche (133–138 s).
- **139–155 s: morph do símbolo** — "©" gigante se desmonta e remonta (149–154 s, densa `denso-copyright-morph-139-151s.jpg`).
- 155–199 s: Capitólio em linha, teclado, câmera, grade de páginas, balões de fala, "SO WHAT?" tipográfico (198–199 s).
- 200–235 s: músicos pictograma se multiplicando em coro (207–219 s), "YOU KNOW SO WHAT" sobre o coro (222–224 s), raio amarelo "WE INTERRUPT THIS BRAINSTORM..." (227–229 s), multidão com lupas (231–243 s).
- 244–280 s: personagem caindo em nuvens (250–253 s), logo CC nasce (261–265 s), fileira infinita de criadores (266–273 s), prédio em perspectiva que se estende (274–280 s).
- 281–330 s: "HOW?" (281–282 s), documento/licença em três leituras (advogado, humano, computador — 286–305 s), "©" × "cc" lado a lado (306–310 s), semáforo de novo (318–322 s), "ALL RIGHTS RESERVED" → "SOME RIGHTS RESERVED" (329–334 s).
- 335–375 s: ícones de mídia em órbita, projetor de cinema (350–354 s), **fecho tipográfico**: o símbolo CC vira a frase "all without asking permission / because permission has already been granted" montada dentro do círculo (361–366 s, densa) e se resolve no logo (367–375 s).
- 376–397 s: créditos em rolagem sobre faixa, com os ícones da licença.

## Inspeção detalhada de eventos
- **Frase-trem (85–89 s)**: duas linhas da mesma frase em escalas diferentes deslizam em sentidos opostos, a maior ("skip the intermediaries") atravessando e saindo da tela — a leitura é forçada pelo movimento; ninguém lê parado, lê **passando**. É o gesto mais próximo de letra de música neste filme.
- **Morph símbolo↔frase (361–366 s)**: o círculo do CC funciona como máscara/recipiente: as palavras nascem dentro dele, quebram a palavra "permission" em duas linhas ("permissio/n") para caber no círculo e depois o símbolo se recompõe. Tipografia constrangida pela forma do logo.
- **Zoom como transição (12–15 s; 43–59 s; 59–61 s)**: quase nunca há corte; a câmera Flash aproxima até um detalhe (guitarra, manchete, frase marcada) virar a cena seguinte. Os 10 picos de diff confirmam: corte é exceção.
- **Colagem com função**: foto (banda, globo), jornal e pictograma vetorial coexistem sem tentar se fundir — cada material mantém sua textura e o contraste é o sentido (mundo real × diagrama).
- Easing aparente: tweens de Flash com aceleração suave e holds longos de leitura; a 12 fps o movimento é econômico, quase slide animado — e funciona porque o texto manda no tempo.

## Análise técnica (observação × interpretação)
- Tipografia: sans-serif pesada em caixa alta para slogans, texto de jornal em serifada na colagem, balões de fala mínimos. A hierarquia é por escala e movimento, não por cor.
- Composição/camadas: fundo branco infinito, elementos flutuando sem cenário; profundidade só por escala (zoom) e sobreposição de pictogramas.
- Relação com som (sem escuta): narração explicativa com música de fundo; visualmente, cada frase importante ganha um **cartaz** ("SO WHAT?", "HOW?", "WE INTERRUPT...") — o equivalente visual do refrão falado. Interpretação: é um filme de argumento onde a tipografia faz o papel que a letra faz num clipe: a frase que fica na cabeça é a que se move.

## Leitura humanizada (interpretação)
Sensação: lousa branca de um professor animado — clareza com humor seco. Gancho: começa com uma banda de verdade e uma história real de fã, não com a tese; a tese chega depois que já estamos dentro. Momento memorável: **85–89 s, a frase que atravessa a tela em duas escalas** — dá vontade de ler em voz alta acompanhando. O que a "música" (narração) ganha: cada conceito abstrato ganha um objeto (semáforo, grade, lupa, multidão) e vira cena. Artesanal/autoral: pictogramas desenhados com economia brutal, piadas visuais secas ("SIGH.", 242 s); parece feito por uma pessoa só — e foi, em Flash, com os arquivos-fonte liberados para remix. Princípio sem copiar: **a frase importante vira cartaz em movimento** — escala, travessia e máscara, em vez de legenda. Ideia original para edit MPB: no refrão de um samba, o verso-chave atravessa a tela em duas escalas sobre fundo de papel claro, enquanto pictogramas simples dos objetos da letra (violão, chapéu, janela) se multiplicam em coro; a palavra final fica presa dentro de um círculo carimbado (o "@tchelo.mp4" como selo) antes de se resolver. Por que merece espaço entre 300: é a prova de que tipografia cinética simples, com holds de leitura e zoom contínuo, sustenta 6:37 de atenção — e tem versão brasileira histórica do iCommons, ponte direta com cultura de remix no Brasil.

## Cards
Style/Technique/Princípio em `../../BIBLIOTECA-DE-ESTILOS/STYLE-M007-lousa-pictograma.md`, `../../BIBLIOTECA-DE-TECNICAS/TECH-M007-frase-trem-e-mascara.md`, `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M007-frase-cartaz.md`.

## Veredito
Método cumprido, licença CC declarada, obra integral, inventário completo, evidências e cards. **ANALISADA_COMPLETA** (ressalva: versão PT-BR inacessível na consulta, 403 não contornado).
