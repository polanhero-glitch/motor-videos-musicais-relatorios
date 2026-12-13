# M086 — Pogo, “Alice” (2007) — o filme que vira instrumento

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: remix de *Alice in Wonderland* (1951) por Pogo, data declarada 2007-07-18, em que vozes e sons do filme são a matéria musical e as cenas são remontadas como performance dessa matéria. Descrição do item: “Remix of Alice In Wonderland (1951)”.
- Fonte direta: https://archive.org/details/youtube-pAwR6w2TgxY — arquivo original oferecido pelo archive.org (“pAwR6w2TgxY.mp4”, 10.963.849 bytes, confere com os metadados) baixado em 2026-12-13.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 163,44 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; filme e sons são material de terceiro protegido — análise interna apenas, não redistribuída; evidências só folhas reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 492×360, 25 fps, H.264, 4.086 frames, SHA-256 `1da1d10d1f9ad45ca22526bcc4d2fee4eff699b6f67483b5b60e3085722e4e9f`.
- Popularidade observada: a página do item mostrava “1,291 Views, 10 Favorites” em consulta de 2026-12-13 — número do item de arquivo nessa data, não audiência total da obra (que circulou no YouTube desde 2007).

## Método
Mesmo pipeline dos Lotes 1–5 (adaptação do piloto M001): todos os **4.086 frames** decodificados e medidos (decode integral em escala reduzida, aspecto preservado), contato 1 fps + 2 densas inspecionadas visualmente com timestamps, envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log. Observação separada de medição e de hipótese; sincronismo fino corte×batida não é alegado (sem escuta) — apenas co-ocorrência medida entre onsets e grupos de mudança. Inventário integral no workspace de validação; aqui vão CSV resumido, métricas, envelope e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Registro da passagem integral
Passagem integral muted no Chrome sobre Xvfb (display virtual, sem escuta): início 2026-12-13T20:09:51.138Z, fim 2026-12-13T20:13:45.604Z, duração 163.45 s, posição final 163.45 s, `ended`=true, 234 amostras a ~1/s com rate 1,0, eventos: play@0.0s, playing@0.0s, pause@163.4s, ended@163.4s. Sem seek, sem pausa intermediária. Capturas da janela em `evidencias/M086/capturas-passagem-integral-M086.jpg`; log completo em `log-reproducao-integral-M086.json`. O tempo de parede (234 s) excedeu a duração sob contenção de CPU de outros agentes na mesma VM; a posição final e o evento `ended` confirmam a reprodução integral sem seek, mas não se alega fluidez de exibição em tempo real.

## Inventário temporal (observado/medido)
- Diff mediano 5,89/255, p90 24,96 (alto), máximo 87,99; 21 cortes candidatos (limiar 73,01) e 231 grupos de mudança a diff ≥ 10 (157 a ≥ 18). Saturação média 65,6% — a obra mais saturada do sexteto, cor de animação clássica sem grade por cima. Blocos extremos: 65–75 s com diff mediano 27,4–29,2 (o break caleidoscópico, de longe o mais agitado) e abertura 0–15 s calma (1,4–4,9).
- Áudio medido: RMS mediano 0,2064, p95 0,3994, silêncio 0,2%, 340 onsets. A partir de 9,9 s os onsets caem em grade quase perfeita de 0,6 s (9,9, 10,5, 11,1, 11,7…) — compatível com pulso de 100 BPM construído dos sons do filme (hipótese por medição, sem escuta). É a grade mais regular dos sete IDs analisados neste recorte.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–14 s — gancho por queda.** Preto, Alice olhando as placas (0,5–3,5 s), a queda no buraco (4–5 s), flutuar colorido (5–8 s), aterrissagem (8,5–9 s) e a lagarta azul fumando em loop quase parado (9,5–14 s, densa 0–16 s). O gancho é narrativo e imediato: em 5 s o espectador já caiu no buraco junto.
2. **14–48 s — motivos apresentados.** Rosa vermelha (14–16 s), gato (17–18 s), morsa e ostrinhas (19–21 s), Alice sentada (22–24 s), porta falante (25–26 s), closes de Alice alternando com flores falantes (27–47 s). Cada motivo entra limpo, como instrumento sendo apresentado antes de tocar junto.
3. **48–64 s — primeira combinação.** Chá maluco (48–49 s), Tweedledee/Tweedledum dançando (50–52 s), mar (53–55 s), cartas (56–58 s), flores (58–64 s). Os motivos começam a se alternar em frases curtas.
4. **64–80 s — break caleidoscópico.** Flores se dissolvem em formas amarelas (64–69 s), fogos de artifício (70–71,5 s), cartas em redemoinho sobre a Alice minúscula (72–74 s) e o abraço giratório do Chapeleiro/Coelho/Alice em loop (74,5–79 s, densa 64–80 s). É o pico visual e o bloco de maior diff mediano (27–29): a imagem vira pura textura rítmica por ~10 s.
5. **80–125 s — reprise em espelho.** Tweedles, morsa, closes de Alice, flores, chá, cartas e rosa retornam em ordem reconhecível (80–124 s): a segunda metade reapresenta os motivos da primeira, como refrão que o olho já sabe cantar.
6. **125–163,4 s — descida e sono.** Alice caindo de novo (125–129 s), sonho dentro do sonho (130–134 s), abraço giratório (135–138 s), Tweedles e morsa uma última vez (139–145 s), Alice sentada entre folhas (146–151 s), Gato de Cheshire (152–153 s) e Alice dormindo na árvore (159–162 s). Fecha onde o filme fecha: acordando do sonho — aqui, dormindo nele.

## Técnica/visual
- **Gancho 1–3 s (observado)**: Alice e as placas já no primeiro segundo útil, queda aos 4 s. Reconhecimento + movimento, sem título.
- **Sistema reproduzível**: motivos visuais curtos apresentados limpos, combinados em frases, um break de textura e reprise em espelho. Custo qualitativo: **baixo/médio** para o motor — é montagem de trechos com partitura de motivos; o break pede um efeito de dissolução/redemoinho simples. (O áudio-remix em si está fora do escopo visual do motor; o que se transfere é a partitura de motivos.)
- **Tipografia integrada**: nenhuma além das placas do próprio filme — a obra prova que sistema forte dispensa texto.
- **Arco**: queda → apresentação de motivos → combinação → break → reprise → sono. Forma musical clássica aplicada a arquivo.

## Leitura humanizada
Sensação: um sonho que aprendeu a contar até quatro. Momento memorável: o break de 64–74 s, quando as flores viram fogos e o filme inteiro vira instrumento de percussão visual. O que a “música” ganha: ela nasce do filme — voz e som de arquivo viram melodia, e a imagem responde como se sempre tivesse dançado aquilo. Autoral: remix de fã da era YouTube inicial (2007), economia total de meios, nenhuma cena nova. Por que merece espaço entre 300: é o remix de performance/arquivo em forma pura — prova de que partitura de motivos + reprise em espelho sustenta 2,7 min sem texto, sem efeito caro e sem material novo.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M086](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M086-a-voz-do-arquivo-e-a-melodia.md). Style: [STYLE-M086](../../BIBLIOTECA-DE-ESTILOS/STYLE-M086-filme-que-vira-instrumento.md). Técnica: [TECH-M086](../../BIBLIOTECA-DE-TECNICAS/TECH-M086-motivos-que-retornam-em-espelho.md). Ideia original derivada: edit de MPB sobre arquivo próprio/licenciado (ex.: show antigo, festa de rua) em que 6–8 motivos visuais curtos são apresentados limpos no verso, combinados no refrão, dissolvidos num break de textura e reapresentados em espelho na segunda metade, fechando no motivo inicial. Sem usar filme, personagens ou sons da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral da fonte que oferece download, autoria e data declaradas nos metadados, inventário completo medido, contato 1 fps + 2 densas inspecionadas, cards e princípio produzidos. Limitações: sem escuta (muted) — a leitura “vozes viram melodia” é a descrição declarada do item combinada à grade de onsets medida, não escuta; popularidade citada é a do item em 2026-12-13; licença não declarada — material de terceiro protegido, uso interno.
