# M036 — Roupa Nova, "A Paz (Heal The World)" (lyric vídeo oficial, 2015) — caligrafia sobre céu noturno, a linha que respira

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: lyric vídeo oficial de "A Paz", versão em português de "Heal The World" gravada pelo Roupa Nova (Brasil), publicado em 2015. Pop romântico/MPB em português; a letra inteira aparece em caligrafia branca fina sobre céu noturno animado (nuvens, lua crescente, neve/partículas de luz), sem nenhum intérprete em tela. É o polo mínimo e contemplativo do lyric video de gravadora brasileira.
- Fonte direta: https://archive.org/details/youtube-OP4KB5FR_Mw — arquivo `OP4KB5FR_Mw.ia.mp4` baixado do download oferecido pelo archive.org em 2026-12-13 (30.898.978 bytes, confere com os metadados; criador declarado: Roupa Nova; data declarada: 2015-04-06).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 312,564 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 854×480, 25 fps, H.264+AAC, 7.814 frames decodificados, SHA-256 `4a3a69cfdf33ba22d486242b9e3dec48b3615e855d9c67b3dd0f858b6951169c`. Cópia comprimida, não master.

## Método
Mesmo pipeline dos Lotes 1–3: todos os **7.814 frames** decodificados e medidos (decode integral 160×90), contato 1 fps + 2 densas (30–46 s a 2 fps, linha se escrevendo sobre nuvens/lua; 78–94 s a 2 fps, neve/partículas ocluindo a caligrafia), envelope/onsets medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem pausada sobre folhas e eventos. Observação separada de hipótese; sincronismo fino linha×voz não é alegado (sem escuta).

## Inventário temporal (observado/medido)
- Diff mediano **2,06**/255, p90 **19,2** — o p90 mais alto do quarteto, mas não por tipografia: são os blocos de neve/partículas (70–100 s, 130–160 s, 200–230 s, diff mediano de bloco entre 12,6 e 19,0) em que flocos grandes atravessam o quadro. Nos blocos de céu calmo o diff mediano cai para 0,65–0,88 (100–130 s, 180–200 s). Os 36 picos de corte detectados estão quase todos dentro dos blocos de neve — o detector lê floco grande como corte; declarado como limitação da medição.
- Luma médio **47,1** (o mais escuro do quarteto) e saturação média **65,2%** (azul/roxo de céu noturno). A caligrafia branca fina é o elemento mais luminoso só nos blocos calmos; na neve, os flocos competem e vencem.
- Áudio medido: RMS mediano 0,176, p95 0,290, máximo 0,369, silêncio 1,9%, 153 onsets pelo critério de salto; envelope não prova correspondência musical.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–30 s — crédito e título em caligrafia.** Preto, depois céu roxo/verde com "Roupa Nova" se escrevendo em script branco (3–9 s) e "A Paz" (10–16 s); primeiras linhas miúdas sobre o céu ("É preciso pensar… nas crianças", 17–29 s). Gancho discreto: a caligrafia se escrevendo é o único evento.
2. **30–72 s — verso sobre nuvens e lua.** Céu azul com mar de nuvens e lua crescente à direita; cada linha se escreve da esquerda para a direita em script branco, fica alguns segundos e desbota ("Pense bem!", 30–32 s; "Deve haver um lugar dentro de seu coração", 35–41 s, densa; "Onde a paz brilhe mais que uma lembrança", 42–46 s). A lua é âncora fixa; a linha nasce pequena, cresce até o tamanho de leitura e some — respiração de linha inteira, sem stagger de palavra.
3. **72–100 s — neve sobre a letra.** Clarão ciano (72 s) e campo de neve/partículas grandes e desfocadas atravessando o quadro; a caligrafia continua no centro, mas flocos passam na frente e atrás dela ("É a força da paz junta todos outra vez", 78–83 s, densa; "Venha, já é hora de acender a chama da vida", 85–90 s; "E fazer a Terra inteira feliz", 91–96 s). Legibilidade cai de propósito ou por descuido — observação: em vários tiles a linha está parcialmente coberta.
4. **100–160 s — céu teal calmo e neve de novo.** Fundo azul-petróleo com brilhos suaves e linhas calmas ("Se você for capaz de soltar a sua voz", 100–106 s; "Deixe que esse canto leve o pranto do mundo", 124–130 s), depois retorno da neve densa com as mesmas linhas do refrão (133–160 s). A estrutura visual é de dois fundos alternados: céu calmo para verso, neve para refrão.
5. **160–230 s — repetição dos dois fundos.** Nuvens/lua de novo (160–180 s), céu teal calmo (180–204 s) e neve (204–230 s), com as linhas do refrão retornando ("Muda, o que já se fez", "É a força da paz…", "Venha, já é hora…"). Nenhum sistema tipográfico novo entra depois dos 100 s; a variação é só de fundo e intensidade de partícula.
6. **230–312,6 s — fecho em nuvens e pinheiros.** Nuvens/lua com as últimas linhas (230–290 s), céu roxo/verde com "inteira feliz" (290–296 s), pinheiros nevados desenhados em fileira sobre o céu (296–309 s) e preto final (310–312,6 s). O único objeto além do céu aparece nos últimos ~15 s.

## Técnica/visual
- **Linha inteira que respira**: a unidade é a linha manuscrita que se escreve, cresce, segura e desbota; não há palavra a palavra, sílaba ou destaque. É o oposto do stagger do M034.
- **Caligrafia como textura de luz**: script branco fino sobre azul escuro funciona como brilho, não como cartaz; em corpo pequeno e traço fino, a legibilidade depende do fundo estar calmo.
- **Oclusão por partícula**: neve/flocos grandes passam na frente da letra (78–94 s, densa) — texto atrás do clima. Nos blocos calmos, a letra está na frente de tudo; na neve, o fundo vira primeiro plano.
- **Dois fundos, nenhum cenário**: nuvens/lua e neve alternam como verso/refrão; a lua fixa à direita é a única âncora compositiva.
- **Relação com a música (hipótese sem escuta)**: neve provavelmente marca refrão/clímax; afirmo a alternância visual medida, não a correspondência fina.

## Leitura humanizada
Sensação: cartão de Natal animado — paz, céu, caligrafia; bonito e genérico ao mesmo tempo. Gancho 1–3 s: fraco de propósito, só o nome se escrevendo no escuro; quem fica, fica pela canção. Momento memorável: a linha se escrevendo sobre o mar de nuvens com a lua ao lado (35–41 s) e, pelo avesso, a neve engolindo a letra (85–90 s). O que a música ganha: um céu para a mensagem de paz; o que perde: qualquer imagem específica do Brasil, do grupo ou da letra além do clima. Espontâneo/artesanal/autoral: produto de gravadora com fundo de banco de animação; a caligrafia é o único gesto autoral. Por que merece espaço entre 300: é o lyric video brasileiro mínimo de linha caligráfica sobre fundo contemplativo — o polo que o motor precisa conhecer para não repetir sem querer, e a prova de que legibilidade fina morre sob partícula; contraponto direto ao papel legível do M035 e à palavra-monumento do M033.

## Transferência (sem copiar)
Princípio: `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M036-paz-nao-grita.md`. Style: `../../BIBLIOTECA-DE-ESTILOS/STYLE-M036-caligrafia-ceu-noturno.md`. Técnica: `../../BIBLIOTECA-DE-TECNICAS/TECH-M036-linha-que-respira-particula.md`. Ideia original derivada: edit de MPB contemplativo (ex. balada de Djavan ou Milton) com linha manuscrita original se escrevendo sobre foto/recorte de céu brasileiro ao entardecer, partícula só atrás da letra e nunca sobre ela, palavra-chave ganhando corpo maior no refrão — sem lua, neve ou script da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted), sincronismo fino é hipótese; detector de corte confunde floco grande com corte nos blocos de neve (declarado); cópia 854×480 comprimida; uso interno, sem redistribuição.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T18:13:01.795Z, fim 2026-12-13T18:18:15.033Z, duração reportada 312.56 s, posição final 312.56 s, `ended=true`, 313 amostras de posição (salto máximo 1.001 s, nenhuma pausada: 0), eventos apenas play, playing, pause, ended. Duração de parede 313 s para 312.6 s de vídeo (rate nominal 1, sem seek/pausa; diferença por contenção de CPU da VM, declarada como limitação). Log bruto: `log-reproducao-integral-M036.json`; player: `player-passagem-integral-M036.html`; capturas da janela durante a reprodução (8, 53, 98, 143, 188, 233, 278 s de parede): `evidencias/M036/capturas-passagem-integral-M036.jpg`. Segunda passagem de inspeção pausada sobre contato 1 fps e densas 30–46 s e 78–94 s.
