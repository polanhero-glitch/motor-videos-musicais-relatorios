# M006 — *Minnie the Moocher* (1932), Fleischer Studios / Cab Calloway

**Status: ANALISADA_COMPLETA** (critérios do protocolo/aditivo §9).

## Identificação e acesso
- Obra: *Minnie the Moocher*, Talkartoon da Fleischer Studios (direção de Dave Fleischer, produção de Max Fleischer), com Cab Calloway and His Orchestra; animação desenhada + rotoscopia da dança de Calloway. 1932.
- Fonte: Internet Archive, item `bb_minnie_the_moocher`, download oferecido. URL direta do item: https://archive.org/details/bb_minnie_the_moocher · arquivo: https://archive.org/download/bb_minnie_the_moocher/bb_minnie_the_moocher_512kb.mp4
- Data de consulta/download: 2026-12-13. **Status de acesso: LOCAL_COMPLETO**.
- Licença/origem: metadados do item declaram `licenseurl: http://creativecommons.org/licenses/publicdomain/` (domínio público, coleções Film Chest Vintage Cartoons / Animation & Cartoons). Evidências limitadas a contato sheets reduzidas mesmo assim.
- Arquivo analisado: derivativo 512kb, 320×240, 29,97 fps, 466,50 s (7:46 — um pouco acima do ideal de 1–7 min, aceito por ser obra integral clássica do território), 13.981 frames + AAC; 34.262.668 bytes; SHA-256 `132e41a8f76b9da6042087cb1e0eb9a6b1a09dd383e1f8d21cfe59b336d9aaab`. Preto e branco; saturação média medida 10,7% (resíduo da cópia), luma média 98,8.

## Método (piloto M001 reaplicado)
Inventário integral dos 13.981 frames (`inventario-M006-frames.csv`), contato sheets 1 fps (4 folhas) + 5 densas em `../evidencias/M006/`. Áudio só medido (`audio-medicao-M006.json`: RMS 0,0088 — cópia baixa —, 294 onsets z>2,2), **sem escuta alegada**.
- **Passagem integral**: 2026-12-13, Chrome for Testing 158.0.8127.107 sobre Xvfb (display virtual), página local mínima com `<video>` muted, `playbackRate=1.0`, sem seek: início 2026-12-13T15:19:10.376Z UTC, fim 2026-12-13T15:26:58.278Z UTC; duração reportada 466.50 s, posição final 466.50 s, `ended=true`; eventos apenas play/playing no início e pause/ended no fim (nenhum seeking/seeked/waiting/stalled); 467 amostras a cada 1 s, nenhuma pausada, rate 1 em todas; tempo de relógio play→ended 467.6 s. Áudio muted, sem escuta alegada. Log bruto: `log-reproducao-integral-M006.json`; captura de verificação durante a reprodução em `../evidencias/M006/captura-passagem-seq-35s.jpg`. Tentativa anterior em paralelo (3 players) foi descartada por esticar o relógio por contenção de CPU e refeita sequencialmente; log da tentativa guardado como `log-tentativa-paralela-M006.json`.
- **Segunda passagem**: contato sheets integrais + densas dos eventos abaixo.

## Inventário temporal (observado/medido)
Diff mediano 3,33/255, p90 10,05, máximo 74,68; 885 frames quase parados (cartões de título e holds de diálogo); 43 picos acima do limiar de corte (diff ≥ 24,63) — aqui sim, cortes de cena clássicos, concentrados na segunda metade musical (280–457 s).
Blocos:
- 0–18 s: cartões "TALKARTOONS / MINNIE THE MOOCHER" e créditos, holds longos.
- **18–63 s: live-action** — Cab Calloway dança diante da orquestra; letreiro "CAB CALLOWAY AND HIS ORCHESTRA" sobreposto (29–37 s). O corpo real apresenta o gesto que a animação vai herdar.
- 63–69 s: cartão "Featuring BETTY BOOP — BIMBO" que se dissolve; **69–71 s: íris** abre para a cena do jantar (densa `denso-iris-69-72s.jpg`).
- 71–128 s: jantar em família, briga com o pai, objetos ganhando vida (flor que murcha na panela, 94–107 s — gag visual sem diálogo).
- 128–180 s: Betty sobe a escada, chora, decide fugir; **180–200 s: a carta** — close no tinteiro "INK", mão escrevendo, página manuscrita legível em tela cheia (192–200 s, densa `denso-carta-180-193s.jpg`): tipografia manuscrita como cena.
- 200–240 s: telefonema, fuga pela janela, encontro com Bimbo, caminhada noturna.
- 240–257 s: caverna, olhos no escuro (245–255 s: só olhos flutuando — economia máxima de desenho).
- **257–266 s: nasce a morsa fantasma** (densa): fumaça sobe (257–259 s), condensa em silhueta translúcida (259,5–260,5 s), ganha rosto e presas em close (261–264,5 s) e recua para o corpo inteiro dançante (265 s) — a rotoscopia de Calloway entra como fantasma.
- 266–360 s: número musical — morsa dança/canta, esqueletos dançam em coro (284–296 s, densa), fantasmas em formação, cadeiras elétricas como coreografia (330–351 s).
- 360–413 s: gato-esqueleto que se multiplica (372–392 s: um corpo vira fileira de gatinhos-fantasma em morph contínuo), morsa volta, Betty e Bimbo abraçados (408–412 s).
- 413–448 s: clímax — multidão de fantasmas, boca gigante que engole a tela (426 s), fuga voando (438–447 s).
- 448–466 s: volta para casa, cama, a carta reaparece sobre a barriga do pai e se transforma em "Home Sweet Home" (454–458 s) — a tipografia fecha a piada; "THE END" (459–464 s).

## Inspeção detalhada de eventos
- **Transição live-action → desenho (63–71 s)**: não há corte direto do palco para o desenho; há cartão tipográfico + íris. A íris funciona como cortina de teatro: fecha um mundo, abre outro.
- **Morph por condensação (257–265 s)**: a morsa não "entra" — ela **condensa** da fumaça em ~8 s, com transparência diminuindo frame a frame; o close do rosto (261–264 s) já traz o gesto de Calloway (cabeça, ombros, presas como batuta). Hipótese: a transparência é o recurso que costura rotoscopia e desenho livre sem denunciar a troca de técnica.
- **Coro como padrão (284–296 s e 372–392 s)**: esqueletos e gatinhos se multiplicam em fileiras sincronizadas — o desenho vira **padronagem rítmica**, quase papel de parede dançante; o morph de um corpo em muitos é contínuo, sem corte.
- **Tipografia-cena (180–200 s; 454–458 s)**: a carta manuscrita ocupa a tela por ~8 s (tempo de leitura real) e volta no fim transformada — texto como objeto narrativo, não legenda.
- Easing aparente: squash-and-stretch clássico, holds de diálogo contrastando com movimento contínuo no número musical; diff mediano baixo (3,33) porque grandes áreas (cenário pintado) ficam paradas enquanto o personagem se move — o oposto do M005, onde tudo se move.

## Análise técnica (observação × interpretação)
- Camadas/oclusão: cenário pintado estático + personagem em cel + efeitos de transparência (fantasmas). A oclusão é teatral: quem está na frente é quem canta.
- Composição: palco frontal quase sempre; a caverna é um palco com cortina de estalactites. A câmera raramente se move — quem dança é o corpo.
- Relação com a música (sem escuta): a estrutura é a de um número de revista — abertura com a estrela real, esquete, e o número musical ocupando a segunda metade inteira (257–448 s, ~3:10). Interpretação: a canção não acompanha a história; a história é a desculpa para a canção tomar a tela, e a rotoscopia garante que o gesto do músico sobreviva dentro do desenho.

## Leitura humanizada (interpretação)
Sensação: cabaré assombrado — graça e arrepio no mesmo gesto. Gancho: o filme começa com o músico de verdade dançando; quando o desenho começa, já sabemos de quem é aquele corpo. Momento memorável: **261 s, o rosto da morsa fantasma em close, cantando com as presas** — o músico virou monstro sem perder o swing. O que a música ganha: um corpo impossível — a voz de Calloway ganha presas, transparência e um coro de esqueletos. Artesanal/autoral: desenho à mão com invenções por segundo (flor que murcha, olhos no escuro, gato que vira fileira); nada é template. Princípio sem copiar: **o gesto do músico transplantado para um corpo desenhado** — a identidade rítmica está no movimento, não no rosto. Ideia original para edit MPB: num edit de Jorge Ben, o violão/recorte do artista em foto real "condensa" em silhueta desenhada que passa a dançar o verso, com coro de objetos da letra (chapéu, guarda-chuva fechado fora — usar violão, pandeiro, janela) multiplicando-se em fileira rítmica no refrão. Por que merece espaço entre 300: é o ancestral direto do clipe animado com o músico dentro do desenho e a prova de que rotoscopia/transparência resolvem a costura foto↔desenho que o motor vai enfrentar.

## Cards
Style/Technique/Princípio em `../../BIBLIOTECA-DE-ESTILOS/STYLE-M006-cabare-assombrado.md`, `../../BIBLIOTECA-DE-TECNICAS/TECH-M006-condensacao-transparente.md`, `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M006-gesto-transplantado.md`.

## Veredito
Método cumprido, licença declarada no item, obra integral, inventário completo, evidências e cards. **ANALISADA_COMPLETA** (duração 7:46 registrada como desvio do ideal).
